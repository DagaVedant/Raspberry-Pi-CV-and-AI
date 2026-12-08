"""One API for every way a program can get frames.

    from visionkit.camera import open_camera
    with open_camera("picamera2", size=(1280, 720), fps=30) as cam:
        frame = cam.read()            # numpy array, shape (H, W, 3), BGR order, dtype uint8
        print(cam.metadata())         # exposure, gain, lux, timestamp ... (what the source knows)

Source strings (or set the CAMERA_SOURCE environment variable):
    picamera2            Pi camera 0 through libcamera + Picamera2           (Way 1)
    picamera2:1          the second Pi 5 camera port
    libcamerasrc         Pi camera through GStreamer into OpenCV             (Way 3)
    gst:<pipeline>       any GStreamer pipeline that ends in appsink
    v4l2:/dev/video8     USB webcam, or any V4L2 device (also libcamerify)    (Way 4)
    http://cam:8090/stream.mjpg   MJPEG stream from camera-service            (Way 5)
    snapshot:http://cam:8090/snapshot.jpg   newest frame on every read()     (Way 5)
    rtsp://mediamtx:8554/cam      RTSP stream from MediaMTX                   (Way 6)
    file:/data/clip.mp4  a recorded video, looped at its own frame rate
    image:/data/photo.jpg   the same still photo on every read (handy for testing models)
    synthetic            moving test pattern with a known "pulse" and "breathing" (no hardware)
    synthetic:pulse=84,breath=12,noise=2
"""
import math
import os
import time

import cv2
import numpy as np


def parse_size(s, default=(1280, 720)):
    if not s:
        return default
    if isinstance(s, (tuple, list)):
        return int(s[0]), int(s[1])
    w, h = str(s).lower().split("x")
    return int(w), int(h)


class Camera:
    """Base class: read() returns one BGR frame; frames() yields them forever."""
    name = "camera"

    def read(self):
        raise NotImplementedError

    def metadata(self):
        return {}

    def set_controls(self, controls):
        """Change exposure, gain, focus ... (only the Pi camera understands these)."""
        return False

    def frames(self, limit=None):
        n = 0
        while limit is None or n < limit:
            yield self.read()
            n += 1

    def close(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


class PiCamera(Camera):
    """Way 1: libcamera through Picamera2. Needs the Raspberry Pi camera packages (mvlab/vision-base on arm64)."""

    def __init__(self, index=0, size=(1280, 720), fps=30, controls=None):
        from picamera2 import Picamera2
        self.name = f"picamera2:{index}"
        self.cam = Picamera2(index)
        frame_us = int(1_000_000 / fps)
        ctl = {"FrameDurationLimits": (frame_us, frame_us)}
        ctl.update(self._supported(controls or {}))
        # RGB888 is stored B, G, R in memory, which is exactly what OpenCV expects
        config = self.cam.create_video_configuration(main={"size": tuple(size), "format": "RGB888"},
                                                     controls=ctl, buffer_count=4)
        self.cam.configure(config)
        self.cam.start()
        self._md = {}

    def read(self):
        request = self.cam.capture_request()
        try:
            frame = request.make_array("main")
            self._md = request.get_metadata()
        finally:
            request.release()
        return frame

    def metadata(self):
        return dict(self._md)

    def _supported(self, controls):
        """Keep only controls this sensor advertises (e.g. AfMode exists on Camera Module 3, not on the HQ camera)."""
        ok = {}
        for k, v in controls.items():
            if k in self.cam.camera_controls:
                ok[k] = tuple(v) if isinstance(v, list) else v
            else:
                print(f"[visionkit] {self.name}: control {k} not supported by this camera, skipped")
        return ok

    def set_controls(self, controls):
        self.cam.set_controls(self._supported(controls))
        return True

    def close(self):
        self.cam.stop()
        self.cam.close()


class CvCamera(Camera):
    """OpenCV VideoCapture: V4L2 devices, GStreamer pipelines, HTTP/RTSP streams and video files."""

    def __init__(self, src, api=cv2.CAP_ANY, size=None, fps=None, loop=False, realtime=False, name=None):
        self.name = name or str(src)
        self.cap = cv2.VideoCapture(src, api)
        if not self.cap.isOpened():
            raise RuntimeError(f"OpenCV could not open {src!r}")
        if size:
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, size[0])
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, size[1])
        if fps:
            self.cap.set(cv2.CAP_PROP_FPS, fps)
        self.loop, self.realtime = loop, realtime
        self.period = 1.0 / (self.cap.get(cv2.CAP_PROP_FPS) or 30)
        self._next = time.monotonic()
        self._count = 0

    def read(self):
        ok, frame = self.cap.read()
        if not ok and self.loop:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ok, frame = self.cap.read()
        if not ok:
            raise RuntimeError(f"no frame from {self.name}")
        if self.realtime:                     # play a file at its own speed, like a live camera
            self._next += self.period
            delay = self._next - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            else:
                self._next = time.monotonic()
        self._count += 1
        return frame

    def metadata(self):
        return {"frame": self._count, "fps_reported": self.cap.get(cv2.CAP_PROP_FPS),
                "width": int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)), "height": int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}

    def close(self):
        self.cap.release()


class SnapshotCamera(Camera):
    """Way 5 (pull): fetch the newest JPEG from camera-service on every read. No buffering, so no lag."""

    def __init__(self, url, timeout=5.0):
        import httpx
        self.name, self.url = url, url
        self.client = httpx.Client(timeout=timeout)
        self._md = {}

    def read(self):
        r = self.client.get(self.url)
        r.raise_for_status()
        frame = cv2.imdecode(np.frombuffer(r.content, np.uint8), cv2.IMREAD_COLOR)
        if frame is None:
            raise RuntimeError("camera-service sent something that is not a JPEG")
        self._md = {k[7:]: v for k, v in r.headers.items() if k.lower().startswith("x-meta-")}
        return frame

    def metadata(self):
        return dict(self._md)

    def close(self):
        self.client.close()


class StillCamera(Camera):
    """Returns the same photo on every read: test a model on a fixed picture."""

    def __init__(self, path, fps=10, realtime=True):
        self.name, self.frame = f"image:{path}", cv2.imread(path)
        if self.frame is None:
            raise RuntimeError(f"cannot read image {path}")
        self.period, self.realtime, self.n = 1 / fps, realtime, 0

    def read(self):
        if self.realtime:
            time.sleep(self.period)
        self.n += 1
        return self.frame.copy()

    def metadata(self):
        return {"frame": self.n, "still": True}


class SyntheticCamera(Camera):
    """A test pattern that behaves like a camera pointed at a person:
    a skin-coloured "face" whose green channel pulses at `pulse` beats per minute (like real skin, about 0.4 %),
    a "chest" that rises and falls at `breath` breaths per minute, a bouncing ball and a clock.
    Time is simulated (frame number / fps), so tests run fast and give the same answer every time."""

    def __init__(self, size=(640, 480), fps=30, pulse=72.0, breath=15.0, noise=2.0, realtime=True, seed=1):
        self.name = "synthetic"
        self.w, self.h = size
        self.fps, self.pulse, self.breath, self.noise, self.realtime = fps, pulse, breath, noise, realtime
        self.n = 0
        self.rng = np.random.default_rng(seed)
        self.t_start = time.monotonic()
        y, x = np.mgrid[0:self.h, 0:self.w]
        self.background = np.dstack([60 + 40 * x / self.w, 70 + 30 * y / self.h, 90 + 0 * x]).astype(np.float32)
        self.face_mask = ((x - self.w * 0.5) / (self.w * 0.13)) ** 2 + ((y - self.h * 0.32) / (self.h * 0.22)) ** 2 <= 1
        # sensor noise: 31 pre-made noise frames used in turn (cheap, still random-looking; 31 is prime so it
        # never lines up with the pulse or breathing period)
        self.noise_frames = [self.rng.normal(0, noise, (self.h, self.w, 3)).astype(np.float32) for _ in range(31)]

    def read(self):
        t = self.n / self.fps
        if self.realtime:
            delay = self.t_start + t - time.monotonic()
            if delay > 0:
                time.sleep(delay)
        img = self.background.copy()
        # chest: a shirt block whose top edge moves up and down with breathing (about 4 px)
        lift = 4.0 * math.sin(2 * math.pi * self.breath / 60 * t)
        top = int(self.h * 0.58 - lift)
        img[top:, int(self.w * 0.30):int(self.w * 0.70)] = (150, 90, 60)
        for k in range(top + 12, self.h, 14):        # stripes give optical flow something to follow
            img[k:k + 4, int(self.w * 0.30):int(self.w * 0.70)] = (120, 70, 50)
        # face: skin tone (B, G, R) with a tiny blood-volume pulse, strongest in green
        p = math.sin(2 * math.pi * self.pulse / 60 * t)
        skin = np.array([120 * (1 + 0.0015 * p), 150 * (1 - 0.004 * p), 200 * (1 - 0.001 * p)], np.float32)
        img[self.face_mask] = skin
        # bouncing ball for motion and tracking
        bx = int((0.5 + 0.4 * math.sin(t * 0.9)) * self.w)
        by = int((0.85 + 0.08 * math.sin(t * 2.3)) * self.h)
        img += self.noise_frames[self.n % len(self.noise_frames)]
        frame = np.clip(img, 0, 255).astype(np.uint8)
        cv2.circle(frame, (bx, by), 18, (0, 200, 255), -1)
        cv2.putText(frame, f"synthetic  t={t:6.2f}s", (10, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
        self.n += 1
        return frame

    def metadata(self):
        return {"synthetic": True, "frame": self.n, "SensorTimestamp": int(self.n / self.fps * 1e9),
                "true_pulse_bpm": self.pulse, "true_breath_bpm": self.breath, "fps": self.fps}


def libcamerasrc_pipeline(size=(1280, 720), fps=30):
    w, h = size
    return (f"libcamerasrc ! video/x-raw,width={w},height={h},framerate={fps}/1 ! videoconvert ! "
            f"video/x-raw,format=BGR ! appsink drop=true max-buffers=1 sync=false")


def _options(spec):
    out = {}
    for part in filter(None, spec.split(",")):
        k, _, v = part.partition("=")
        out[k.strip()] = float(v)
    return out


def default_source():
    if os.environ.get("CAMERA_SOURCE"):
        return os.environ["CAMERA_SOURCE"]
    try:
        import picamera2  # noqa: F401
        return "picamera2"
    except ImportError:
        return "synthetic"


def open_camera(source=None, size=None, fps=None, controls=None, realtime=True):
    """Open any source listed in the module docstring and return a Camera."""
    source = source or default_source()
    size = parse_size(size or os.environ.get("CAMERA_SIZE"), (1280, 720))
    fps = int(fps or os.environ.get("CAMERA_FPS", 30))
    if source.startswith("picamera2"):
        index = int(source.split(":")[1]) if ":" in source else 0
        return PiCamera(index, size, fps, controls)
    if source == "libcamerasrc":
        return CvCamera(libcamerasrc_pipeline(size, fps), cv2.CAP_GSTREAMER, name="libcamerasrc")
    if source.startswith("gst:"):
        return CvCamera(source[4:], cv2.CAP_GSTREAMER, name="gstreamer")
    if source.startswith("v4l2:"):
        dev = source[5:]
        return CvCamera(int(dev) if dev.isdigit() else dev, cv2.CAP_V4L2, size, fps)
    if source.startswith("snapshot:"):
        return SnapshotCamera(source[9:])
    if source.startswith(("http://", "https://", "rtsp://")):
        return CvCamera(source, cv2.CAP_FFMPEG)
    if source.startswith("file:"):
        return CvCamera(source[5:], cv2.CAP_ANY, loop=True, realtime=realtime)
    if source.startswith("image:"):
        return StillCamera(source[6:], realtime=realtime)
    if source.startswith("synthetic"):
        opt = _options(source.partition(":")[2])
        return SyntheticCamera(size if size != (1280, 720) else (640, 480), fps, opt.get("pulse", 72.0),
                               opt.get("breath", 15.0), opt.get("noise", 2.0), realtime)
    raise ValueError(f"unknown camera source {source!r}")


class FPSMeter:
    """Measures frames per second over a sliding window: fps = meter.tick()."""

    def __init__(self, window=30):
        self.times = []
        self.window = window

    def tick(self):
        self.times.append(time.monotonic())
        self.times = self.times[-self.window:]
        if len(self.times) < 2:
            return 0.0
        return (len(self.times) - 1) / (self.times[-1] - self.times[0])
