"""
camera-service: the ONE program that owns the camera and shares its pictures with everyone else over HTTP.

WHY?
    A libcamera camera can be opened by only ONE program at a time. Instead of programs fighting over it,
    this small web service opens it once, keeps the newest picture in memory, and serves it to anyone:

    GET  /              a viewer page for your browser
    GET  /stream.mjpg   MJPEG video: an endless series of JPEG pictures (browsers, OpenCV, VLC, MediaMTX)
    GET  /snapshot.jpg  the newest picture as one JPEG; camera settings in "X-Meta-..." headers
    GET  /meta          JSON: camera source, size, measured fps, exposure, gain, light level ...
    GET  /health        200 = a picture arrived in the last 3 s; 503 = something is wrong (Docker's health check)
    POST /controls      change camera settings, e.g. {"ExposureTime": 10000, "AnalogueGain": 2.0}
    POST /profile/NAME  apply the settings in profiles/NAME.json (indoor, daylight, lowlight, closeup, health, health_50hz)

HOW IT WORKS
    One background THREAD reads pictures from the camera forever and stores the newest one.
    Flask (a small web framework) answers web requests at the same time, using that newest picture.

Settings come from environment variables (set in your shell or Docker):
    CAMERA_SOURCE, CAMERA_SIZE (e.g. 1280x720), CAMERA_FPS, CAMERA_PROFILE, JPEG_QUALITY, PORT
"""

import json
import os
import threading            # lets the camera loop run at the same time as the web server
import time

import cv2
from flask import Flask, Response, jsonify, request

from visionkit.camera import FPSMeter, open_camera

PORT = int(os.environ.get("PORT", 8090))
JPEG_QUALITY = int(os.environ.get("JPEG_QUALITY", 80))
PROFILES_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "profiles")

app = Flask(__name__)

# The shared "state": the newest picture and facts about it. Both the camera thread and the web
# requests use it, so every access is protected by a LOCK (only one thread at a time may touch it).
state = {"jpeg": None, "meta": {}, "fps": 0.0, "t": 0.0, "error": None, "frames": 0}
lock = threading.Condition()       # a Condition is a lock that can also "wait until something changes"
cam = None                         # the open camera (set by the camera thread)


def load_profile(name):
    """Read profiles/<name>.json: a dictionary of camera controls."""
    with open(os.path.join(PROFILES_FOLDER, f"{name}.json")) as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# The camera thread: grab pictures forever. If the camera fails (a loose cable, a restart),
# wait 3 seconds and open it again, so the service heals itself.
# ---------------------------------------------------------------------------
def capture_loop():
    global cam
    fps_meter = FPSMeter()
    while True:
        try:
            profile_name = os.environ.get("CAMERA_PROFILE")
            controls = load_profile(profile_name) if profile_name else None
            cam = open_camera(controls=controls)              # CAMERA_SOURCE decides which kind of camera
            print(f"[camera-service] opened {cam.name}", flush=True)
            while True:
                frame = cam.read()
                _, jpeg = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY])
                with lock:                                    # update the shared state safely
                    state["jpeg"] = jpeg.tobytes()
                    state["meta"] = cam.metadata()
                    state["fps"] = fps_meter.tick()
                    state["t"] = time.time()
                    state["error"] = None
                    state["frames"] = state["frames"] + 1
                    state["size"] = f"{frame.shape[1]}x{frame.shape[0]}"
                    lock.notify_all()                         # wake up any stream that waits for a new picture
        except Exception as error:      # keep the service alive and report the problem on /meta
            print(f"[camera-service] camera error: {error!r}; retrying in 3 s", flush=True)
            with lock:
                state["error"] = repr(error)
            try:
                if cam:
                    cam.close()
            except Exception:
                pass
            time.sleep(3)


def simple_meta():
    """Only small, JSON-friendly values (libcamera metadata can also contain big arrays)."""
    keep = ("ExposureTime", "AnalogueGain", "DigitalGain", "Lux", "ColourTemperature", "LensPosition", "FocusFoM",
            "SensorTimestamp", "AfState", "FrameDuration", "synthetic", "true_pulse_bpm", "true_breath_bpm", "frame")
    result = {}
    for key, value in state["meta"].items():
        if key in keep and isinstance(value, (int, float, str, bool)):
            result[key] = value
    return result


# ---------------------------------------------------------------------------
# The web pages ("routes"). @app.get("/path") means: run this function for GET requests to /path.
# ---------------------------------------------------------------------------
@app.get("/")
def index():
    """A tiny web page: the live stream plus the metadata, refreshed every second by JavaScript."""
    return """<!doctype html><title>camera-service</title>
<style>body{font-family:sans-serif;background:#111;color:#eee;margin:16px}img{max-width:100%;border:2px solid #2dd4bf}
pre{background:#222;padding:8px}</style>
<h2>camera-service</h2><img src="/stream.mjpg"><pre id="m"></pre>
<script>setInterval(async()=>{document.getElementById('m').textContent=
JSON.stringify(await (await fetch('/meta')).json(),null,1)},1000)</script>"""


@app.get("/stream.mjpg")
def stream():
    """MJPEG: a never-ending reply. Each part is one JPEG, separated by the marker "--frame"."""
    def generate():
        last_sent = None
        while True:
            with lock:
                # sleep until there is a NEW picture (or 5 seconds pass)
                lock.wait_for(lambda: state["jpeg"] is not None and state["jpeg"] is not last_sent, timeout=5)
                jpeg = last_sent = state["jpeg"]
            if jpeg:
                yield (b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: " + str(len(jpeg)).encode()
                       + b"\r\n\r\n" + jpeg + b"\r\n")
    return Response(generate(), mimetype="multipart/x-mixed-replace; boundary=frame")


@app.get("/snapshot.jpg")
def snapshot():
    """The newest picture, with the camera settings as X-Meta-... headers."""
    with lock:
        jpeg = state["jpeg"]
    if jpeg is None:
        return Response("no picture yet", status=503)
    headers = {}
    for key, value in simple_meta().items():
        headers[f"X-Meta-{key}"] = str(value)
    return Response(jpeg, mimetype="image/jpeg", headers=headers)


@app.get("/meta")
def meta():
    with lock:
        age = round(time.time() - state["t"], 2) if state["t"] else None
        return jsonify(source=getattr(cam, "name", None), size=state.get("size"), fps=round(state["fps"], 1),
                       frames=state["frames"], age_s=age, error=state["error"], metadata=simple_meta())


@app.get("/health")
def health():
    fresh = state["t"] and time.time() - state["t"] < 3
    if fresh:
        return jsonify(ok=True, fps=round(state["fps"], 1)), 200
    return jsonify(ok=False, error=state["error"]), 503


@app.post("/controls")
def controls():
    """Change camera settings: the request body is JSON, e.g. {"ExposureTime": 10000}."""
    applied = cam is not None and cam.set_controls(request.get_json(force=True))
    note = None if applied else "this camera source has no adjustable controls"
    return jsonify(applied=bool(applied), note=note)


@app.post("/profile/<name>")
def profile(name):
    """Apply a saved profile, e.g. POST /profile/health."""
    try:
        settings = load_profile(name)
    except FileNotFoundError:
        return jsonify(error=f"there is no profile called {name}"), 404
    applied = cam is not None and cam.set_controls(settings)
    return jsonify(profile=name, controls=settings, applied=bool(applied))


if __name__ == "__main__":
    # start the camera loop in the background (daemon = it stops when the program stops) ...
    threading.Thread(target=capture_loop, daemon=True).start()
    # ... and the web server in the foreground. threaded=True lets many browsers watch at once.
    app.run(host="0.0.0.0", port=PORT, threaded=True)
