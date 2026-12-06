"""easyvision: a camera helper. It hides the plumbing so each program can focus on one vision idea.

    import easyvision as ev
    ev.start("Live mirror")                   # read the command line, open the browser view
    for frame in ev.frames(test="people"):    # camera pictures, one after another (a test video with --test)
        ev.show(frame)                        # watch at http://<your-pi>.local:8080

What is in here:
    start, option, frames, picture, show, slider, button, choice, now, fps, write, save, save_photo,
    find_faces, face_details, find_hands, gesture, find_pose, person_mask, embed, ask_ai, ai_ready,
    ask_ai_tools, ask_router, router_ready, mcp_call, pose_numbers, hand_numbers,
    camera_controls, led, buzzer, servo, push_button, motion_sensor, save_example, load_examples, sticker

Command line, for every program:
    --test            use the test video / picture instead of the camera, and stop after a few seconds
    --frames N        stop after N frames
    --source X        camera (default), test:<name>, a video file, or webcam0
    --set name=value  start a slider or choice at this value (used by the checker)
    --<name> <value>  program options read with ev.option(name, default)
"""
import csv
import json
import os
import signal
import sys
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import cv2
import numpy as np

os.environ.setdefault("GLOG_minloglevel", "2")          # keep MediaPipe's start-up messages out of the output
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
ROUTER_URL = os.environ.get("ROUTER_URL", "http://ai-router:4000")
HERE = os.path.dirname(os.path.abspath(__file__))
CAMERA_URL = os.environ.get("CAMERA_URL", "http://localhost:8090")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://ollama:11434")
PORT = int(os.environ.get("EV_PORT", 8080))
TEST_FPS = 15                       # in test mode, "time" moves on 1/15 s per frame, so countdowns always behave the same

_state = {"title": "easyvision", "test": False, "max_frames": None, "source": None, "frame_no": 0,
          "started": time.time(), "fps": 0.0, "stop": False, "view": True, "name": "app"}
_options, _presets = {}, {}
_windows, _controls, _pressed = {}, {}, set()
_lock = threading.Lock()
_server = None


# ------------------------------------------------------------------ starting
def start(title="easyvision", test_default=None):
    """Read the command line and get ready. Call this once, at the top of every program."""
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--test":
            _state["test"] = True
        elif a == "--no-view":
            _state["view"] = False
        elif a == "--frames" and i + 1 < len(args):
            _state["max_frames"] = int(args[i + 1])
            i += 1
        elif a == "--source" and i + 1 < len(args):
            _state["source"] = args[i + 1]
            i += 1
        elif a == "--set" and i + 1 < len(args):
            name, _, value = args[i + 1].partition("=")
            _presets[name] = value
            i += 1
        elif a.startswith("--") and i + 1 < len(args) and not args[i + 1].startswith("--"):
            _options[a[2:]] = args[i + 1]
            i += 1
        i += 1
    _state["title"] = title
    script = os.path.abspath(sys.argv[0])
    projects = os.path.join(HERE, "projects")
    projects = os.path.join(HERE, "projects")
    if script.startswith(projects):                           # projects/colour/pop.py -> colour/pop
        _state["name"] = os.path.relpath(script, projects)[:-3]
    elif script.startswith(projects):                     # projects/t1_speed_trap/app.py -> t1_speed_trap
        _state["name"] = os.path.basename(os.path.dirname(script))
    else:
        _state["name"] = os.path.basename(script)[:-3]
    if _state["test"]:
        _state["view"] = "--view" in args
        if _state["max_frames"] is None:
            _state["max_frames"] = 90
    signal.signal(signal.SIGINT, _on_ctrl_c)
    if _state["view"]:
        _start_viewer()
    print(f"== {title}" + ("  (test mode)" if _state["test"] else ""), flush=True)


def _on_ctrl_c(*_):
    if _state["stop"]:                      # a second Ctrl+C really quits
        raise KeyboardInterrupt
    _state["stop"] = True
    print("\nstopping... (finishing this frame)", flush=True)


def option(name, default):
    """A setting from the command line (--name value), with the same type as the default."""
    if name not in _options:
        return default
    value = _options[name]
    if isinstance(default, bool):
        return value.lower() in ("1", "yes", "true", "on")
    if isinstance(default, int):
        return int(float(value))
    if isinstance(default, float):
        return float(value)
    return value


def is_test():
    return _state["test"]


# ------------------------------------------------------------------ pictures in
def _test_path(name):
    folder = os.path.join(HERE, "testmedia")
    for ext in ("", ".mp4", ".jpg", ".png"):
        path = os.path.join(folder, name + ext)
        if os.path.isfile(path):
            return path
    sys.exit(f"test media '{name}' is not in this repo: add --source your_file")


def _open_source(test):
    src = _state["source"]
    if src is None:
        src = f"test:{test}" if _state["test"] else "camera"
    if src.startswith("test:"):
        return cv2.VideoCapture(_test_path(src[5:])), src
    if src == "camera":
        return cv2.VideoCapture(CAMERA_URL + "/stream.mjpg"), src
    if src.startswith("webcam"):
        return cv2.VideoCapture(int(src[6:] or 0)), src
    return cv2.VideoCapture(src), src


def frames(test="people", loop=True):
    """Camera pictures, one after another, until you press Ctrl+C (or the test video has run long enough)."""
    video, src = _open_source(test)
    if not video.isOpened():
        hint = "start the camera with:  make camera" if src == "camera" else "check the file name"
        sys.exit(f"cannot open {src}: {hint}")
    still = None
    if src.startswith("test:") and _test_path(src[5:]).endswith((".jpg", ".png")):
        ok, still = video.read()                         # a still test picture: repeat it
    count, t0 = 0, time.time()
    while not _state["stop"]:
        if still is not None:
            ok, frame = True, still.copy()
        else:
            ok, frame = video.read()
            if not ok and loop and src.startswith("test:"):
                video.set(cv2.CAP_PROP_POS_FRAMES, 0)    # test videos play in a loop
                ok, frame = video.read()
        if not ok:
            if src == "camera":
                print("the camera stream stopped; trying again in 1 s", flush=True)
                time.sleep(1)
                video = cv2.VideoCapture(CAMERA_URL + "/stream.mjpg")
                continue
            break
        count += 1
        _state["frame_no"] = count
        elapsed = time.time() - t0
        if elapsed > 0:
            _state["fps"] = 0.9 * _state["fps"] + 0.1 * (count / elapsed) if count > 5 else count / elapsed
        yield frame
        if _state["max_frames"] and count >= _state["max_frames"]:
            break
    video.release()


def frames_left():
    """How many pictures are left before a test run stops (a very big number when running live)."""
    if _state["max_frames"]:
        return _state["max_frames"] - _state["frame_no"]
    return 10 ** 9


def picture(test="selfie"):
    """ONE picture: a camera snapshot, the test picture with --test, or a photo file with --source my_photo.jpg."""
    src = _state["source"] or ""
    if os.path.isfile(src):                               # your own photo (or the first frame of a video)
        img = cv2.imread(src)
        if img is None:
            ok, img = cv2.VideoCapture(src).read()
        return img
    if _state["test"] or src.startswith("test:"):
        name = (_state["source"] or "")[5:] if (_state["source"] or "").startswith("test:") else test
        img = cv2.imread(_test_path(name))
        if img is None:                                   # a test video: take its first frame
            ok, img = cv2.VideoCapture(_test_path(name)).read()
        return img
    try:
        data = urllib.request.urlopen(CAMERA_URL + "/snapshot.jpg", timeout=10).read()
    except OSError:
        sys.exit("cannot reach the camera: start it with  make camera")
    return cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)


def camera_controls(settings):
    """Change the real camera's settings, e.g. {"ExposureTime": 10000, "AnalogueGain": 2.0}.
    Returns True if the camera took them (a test video or a webcam has no such controls)."""
    if _state["test"]:
        return False
    req = urllib.request.Request(CAMERA_URL + "/controls", json.dumps(settings).encode(), {"Content-Type": "application/json"})
    try:
        return bool(json.loads(urllib.request.urlopen(req, timeout=5).read()).get("applied"))
    except OSError:
        return False


def now():
    """Seconds since the program started. In test mode it is 'video time' (1/15 s per frame), so timers always agree."""
    if _state["test"]:
        return _state["frame_no"] / TEST_FPS
    return time.time() - _state["started"]


def fps():
    """How many pictures per second the loop is really handling."""
    return round(_state["fps"], 1)


# ------------------------------------------------------------------ the browser view
def show(picture, name="booth"):
    """Show a picture in the browser view (http://<your-pi>.local:8080). Several names = several windows."""
    if not _state["view"]:
        return
    if picture.dtype != np.uint8:
        picture = np.clip(picture, 0, 255).astype(np.uint8)
    ok, jpg = cv2.imencode(".jpg", picture, [cv2.IMWRITE_JPEG_QUALITY, 80])
    if ok:
        with _lock:
            _windows[name] = jpg.tobytes()


def slider(name, start, low, high):
    """A slider in the browser view. Returns its current value (a whole number if start, low and high are)."""
    whole = isinstance(start, int) and isinstance(low, int) and isinstance(high, int)
    with _lock:
        if name not in _controls:
            value = _presets.get(name, start)
            _controls[name] = {"kind": "slider", "value": float(value), "min": low, "max": high,
                               "step": 1 if whole else round((high - low) / 100, 4)}
        value = _controls[name]["value"]
    return int(round(value)) if whole else float(value)


def choice(name, options):
    """A row of buttons to pick one option. Returns the option picked now.
    In test mode it moves to the next option every 20 frames, so every option gets tried."""
    with _lock:
        if name not in _controls:
            first = _presets.get(name, options[0])
            _controls[name] = {"kind": "choice", "value": first if first in options else options[0], "options": list(options)}
        if _state["test"] and name not in _presets:
            _controls[name]["value"] = options[(_state["frame_no"] // 20) % len(options)]
        return _controls[name]["value"]


def button(name):
    """A button in the browser view. True ONCE each time it is pressed.
    In test mode it 'presses itself' at frame 10 and then every 40 frames
    (except buttons that clear, reset or delete things: those are never pressed in a test)."""
    with _lock:
        if name not in _controls:
            _controls[name] = {"kind": "button"}
        if _state["test"]:
            if any(word in name.lower() for word in ("clear", "reset", "delete")):
                return False
            n = _state["frame_no"]
            return n == 10 or (n > 10 and (n - 10) % 40 == 0)
        if name in _pressed:
            _pressed.discard(name)
            return True
    return False


PAGE = """<!doctype html><html><head><meta name=viewport content="width=device-width,initial-scale=1">
<title>%TITLE%</title><style>
body{margin:0;font-family:system-ui,sans-serif;background:#0b1626;color:#e6edf5}
header{padding:12px 18px;background:#0e9f8e;font-weight:700;font-size:18px;display:flex;justify-content:space-between}
main{display:flex;flex-wrap:wrap;gap:14px;padding:14px}
figure{margin:0;background:#13233a;border-radius:12px;padding:8px;flex:1 1 420px;max-width:960px}
figure img{width:100%;border-radius:8px;display:block}figcaption{font-size:13px;color:#9fb3c8;padding:4px 2px}
#controls{flex:1 1 260px;max-width:380px;background:#13233a;border-radius:12px;padding:12px}
.c{margin:10px 0}.c label{display:flex;justify-content:space-between;font-size:14px}
input[type=range]{width:100%}button{background:#e89b2d;color:#111;border:0;border-radius:20px;padding:9px 16px;
margin:3px;font-weight:700;font-size:14px}button.on{background:#7fe3d4}button.big{background:#e8604c;color:#fff;width:100%;font-size:17px}
</style></head><body><header><span>%TITLE%</span><span id=fps></span></header><main id=main><div id=controls></div></main>
<script>
let shown="";
async function tick(){
 const s=await (await fetch('/state.json')).json();
 document.getElementById('fps').textContent=s.fps+' fps';
 const key=JSON.stringify([s.windows,s.controls.map(c=>[c.name,c.kind,c.options])]);
 if(key!==shown){shown=key;
  const m=document.getElementById('main');m.querySelectorAll('figure').forEach(f=>f.remove());
  for(const w of s.windows){const f=document.createElement('figure');
   f.innerHTML='<img src="/stream/'+encodeURIComponent(w)+'.mjpg"><figcaption>'+w+'</figcaption>';
   m.insertBefore(f,document.getElementById('controls'));}
  const c=document.getElementById('controls');c.innerHTML=s.controls.length?'':'<small>no controls here</small>';
  for(const x of s.controls){const d=document.createElement('div');d.className='c';
   if(x.kind==='slider'){d.innerHTML='<label><span>'+x.name+'</span><b id="v_'+x.name+'">'+x.value+'</b></label>'+
     '<input type=range min='+x.min+' max='+x.max+' step='+x.step+' value='+x.value+'>';
     d.querySelector('input').oninput=e=>{document.getElementById('v_'+x.name).textContent=e.target.value;
       fetch('/set?name='+encodeURIComponent(x.name)+'&value='+e.target.value);};}
   else if(x.kind==='button'){d.innerHTML='<button class=big>'+x.name+'</button>';
     d.querySelector('button').onclick=()=>fetch('/press?name='+encodeURIComponent(x.name));}
   else {d.innerHTML='<label><span>'+x.name+'</span></label>'+x.options.map(o=>'<button data-o="'+o+'">'+o+'</button>').join('');
     d.querySelectorAll('button').forEach(b=>{if(b.dataset.o===x.value)b.className='on';
       b.onclick=()=>{fetch('/set?name='+encodeURIComponent(x.name)+'&value='+encodeURIComponent(b.dataset.o));
       d.querySelectorAll('button').forEach(o=>o.className='');b.className='on';};});}
   c.appendChild(d);}}
}
setInterval(tick,1000);tick();
</script></body></html>"""


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(url.query))
        try:
            if url.path == "/":
                self._send(200, "text/html", PAGE.replace("%TITLE%", _state["title"]).encode())
            elif url.path == "/state.json":
                with _lock:
                    controls = [dict(name=n, **c) for n, c in _controls.items()]
                    state = {"windows": sorted(_windows), "controls": controls, "fps": fps()}
                self._send(200, "application/json", json.dumps(state).encode())
            elif url.path == "/set":
                with _lock:
                    c = _controls.get(q.get("name"))
                    if c and c["kind"] == "slider":
                        c["value"] = float(q.get("value", c["value"]))
                    elif c and c["kind"] == "choice":
                        c["value"] = q.get("value", c["value"])
                self._send(204, "text/plain", b"")
            elif url.path == "/press":
                with _lock:
                    _pressed.add(q.get("name"))
                self._send(204, "text/plain", b"")
            elif url.path.startswith("/stream/"):
                self._stream(urllib.parse.unquote(url.path[8:]).removesuffix(".mjpg"))
            else:
                self._send(404, "text/plain", b"not found")
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _send(self, code, kind, body):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _stream(self, name):
        self.send_response(200)
        self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
        self.end_headers()
        last = None
        while True:
            with _lock:
                jpg = _windows.get(name)
            if jpg is not None and jpg is not last:
                self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + jpg + b"\r\n")
                last = jpg
            time.sleep(0.03)

    def log_message(self, *args):
        pass


def _start_viewer():
    global _server
    if _server is None:
        try:
            _server = ThreadingHTTPServer(("0.0.0.0", PORT), _Handler)
        except OSError:
            print(f"(the browser view could not start: is another program still using port {PORT}?)", flush=True)
            _state["view"] = False
            return
        threading.Thread(target=_server.serve_forever, daemon=True).start()
        print(f"browser view: http://<your-pi>.local:{PORT}   (Ctrl+C to stop)", flush=True)


# ------------------------------------------------------------------ drawing and saving
_PLAIN = {"\u2014": " - ", "\u2013": "-", "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2026": "...",
          "\n": " ", "\u00b0": " deg"}


def write(picture, text, x, y, size=1.0, colour=(255, 255, 255)):
    """Big readable text with a dark outline. OpenCV can only draw plain letters: dashes and curly quotes are
    replaced by plain ones; emoji and accents are left out."""
    text = str(text)
    for fancy, plain in _PLAIN.items():
        text = text.replace(fancy, plain)
    text = text.encode("ascii", "ignore").decode()
    font = cv2.FONT_HERSHEY_DUPLEX
    cv2.putText(picture, text, (int(x), int(y)), font, size, (0, 0, 0), max(3, int(size * 5)), cv2.LINE_AA)
    cv2.putText(picture, text, (int(x), int(y)), font, size, colour, max(1, int(size * 2)), cv2.LINE_AA)
    return picture


def _results():
    folder = os.path.join(HERE, "data", "results", _state["name"])
    os.makedirs(folder, exist_ok=True)
    return folder


def save(picture, name):
    """Save a result picture into data/results/<program>/<name>.png."""
    path = os.path.join(_results(), name + ".png")
    cv2.imwrite(path, picture)
    return path


def save_photo(picture, tag="photo"):
    """Save a booth photo into data/photos/ with the date and time in its name. Returns the file name."""
    folder = os.path.join(HERE, "data", "test_photos" if _state["test"] else "photos")
    os.makedirs(folder, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S") + f"-{_state['frame_no']:04d}"
    path = os.path.join(folder, f"{stamp}_{tag}.jpg")
    cv2.imwrite(path, picture, [cv2.IMWRITE_JPEG_QUALITY, 92])
    return path


def sticker(picture, name, x, y, width):
    """Put a PNG sticker (with see-through parts) on the picture, centred on (x, y), `width` pixels wide."""
    art = cv2.imread(os.path.join(HERE, "testmedia", "stickers", name + ".png"), cv2.IMREAD_UNCHANGED)
    if art is None or width < 4:
        return picture
    h = max(1, int(art.shape[0] * width / art.shape[1]))
    art = cv2.resize(art, (int(width), h), interpolation=cv2.INTER_AREA)
    x0, y0 = int(x - width / 2), int(y - h / 2)
    xa, ya = max(0, x0), max(0, y0)
    xb, yb = min(picture.shape[1], x0 + art.shape[1]), min(picture.shape[0], y0 + h)
    if xb <= xa or yb <= ya:
        return picture
    part = art[ya - y0:yb - y0, xa - x0:xb - x0]
    alpha = part[:, :, 3:4].astype(np.float32) / 255
    region = picture[ya:yb, xa:xb].astype(np.float32)
    picture[ya:yb, xa:xb] = (alpha * part[:, :, :3] + (1 - alpha) * region).astype(np.uint8)
    return picture


# ------------------------------------------------------------------ AI helpers (MediaPipe, on the Pi)
MODELS = {
    "face_detector": "face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite",
    "face_landmarker": "face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "hand_landmarker": "hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task",
    "gesture_recognizer": "gesture_recognizer/gesture_recognizer/float16/1/gesture_recognizer.task",
    "pose_landmarker_lite": "pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task",
    "selfie_segmenter": "image_segmenter/selfie_segmenter/float16/latest/selfie_segmenter.tflite",
    "mobilenet_v3_small": "image_embedder/mobilenet_v3_small/float32/1/mobilenet_v3_small.tflite",
}
_tasks = {}


def _model(name):
    folder = os.path.join(os.environ.get("VISIONKIT_MODELS", os.path.join(HERE, "models")), "mediapipe")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, os.path.basename(MODELS[name]))
    if not os.path.exists(path):
        print(f"(downloading the {name} model once...)", flush=True)
        urllib.request.urlretrieve("https://storage.googleapis.com/mediapipe-models/" + MODELS[name], path + ".part")
        os.replace(path + ".part", path)
    return path


def _task(kind):
    if kind in _tasks:
        return _tasks[kind]
    from mediapipe.tasks.python import BaseOptions, vision
    if kind == "faces":
        t = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(
            base_options=BaseOptions(model_asset_path=_model("face_detector")), min_detection_confidence=0.5))
    elif kind == "face_details":
        t = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=_model("face_landmarker")), num_faces=4,
            output_face_blendshapes=True))
    elif kind == "hands":
        t = vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=_model("hand_landmarker")), num_hands=2))
    elif kind == "gesture":
        t = vision.GestureRecognizer.create_from_options(vision.GestureRecognizerOptions(
            base_options=BaseOptions(model_asset_path=_model("gesture_recognizer")), num_hands=2))
    elif kind == "pose":
        t = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=_model("pose_landmarker_lite")), num_poses=1))
    elif kind == "mask":
        t = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=BaseOptions(model_asset_path=_model("selfie_segmenter")), output_confidence_masks=True))
    else:
        t = vision.ImageEmbedder.create_from_options(vision.ImageEmbedderOptions(
            base_options=BaseOptions(model_asset_path=_model("mobilenet_v3_small")), l2_normalize=True))
    _tasks[kind] = t
    return t


def _mp(picture):
    import mediapipe as mp
    return mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(picture, cv2.COLOR_BGR2RGB))


def find_faces(picture):
    """Faces in the picture: a list of dictionaries with x, y, w, h (the box), score, and eye/nose/mouth points."""
    h, w = picture.shape[:2]
    faces = []
    for d in _task("faces").detect(_mp(picture)).detections:
        b = d.bounding_box
        k = [(int(p.x * w), int(p.y * h)) for p in d.keypoints]
        faces.append({"x": b.origin_x, "y": b.origin_y, "w": b.width, "h": b.height,
                      "score": round(d.categories[0].score, 2),
                      "right_eye": k[0], "left_eye": k[1], "nose": k[2], "mouth": k[3]})
    return faces


FACE_POINTS = {"forehead": 10, "chin": 152, "nose": 1, "left_eye": 159, "right_eye": 386,
               "left_eye_outer": 33, "right_eye_outer": 263, "mouth_left": 61, "mouth_right": 291,
               "top_lip": 13, "bottom_lip": 14, "left_cheek": 50, "right_cheek": 280}


def face_details(picture):
    """Up to 4 faces, each with named points (forehead, chin, eyes, mouth...) and expression scores 0..1:
    smile, blink_left, blink_right, mouth_open."""
    h, w = picture.shape[:2]
    res = _task("face_details").detect(_mp(picture))
    faces = []
    for i, marks in enumerate(res.face_landmarks):
        points = {name: (int(marks[n].x * w), int(marks[n].y * h)) for name, n in FACE_POINTS.items()}
        shapes = {c.category_name: c.score for c in res.face_blendshapes[i]} if res.face_blendshapes else {}
        faces.append({"points": points,
                      "smile": round((shapes.get("mouthSmileLeft", 0) + shapes.get("mouthSmileRight", 0)) / 2, 2),
                      "blink_left": round(shapes.get("eyeBlinkLeft", 0), 2),
                      "blink_right": round(shapes.get("eyeBlinkRight", 0), 2),
                      "mouth_open": round(shapes.get("jawOpen", 0), 2)})
    return faces


FINGER_TIPS = {"thumb": 4, "index": 8, "middle": 12, "ring": 16, "pinky": 20, "wrist": 0}


def find_hands(picture):
    """Up to 2 hands: each has 'side' (Left/Right), 'points' (21 (x, y) points) and 'tips' (named fingertips)."""
    h, w = picture.shape[:2]
    res = _task("hands").detect(_mp(picture))
    hands = []
    for i, marks in enumerate(res.hand_landmarks):
        pts = [(int(p.x * w), int(p.y * h)) for p in marks]
        side = res.handedness[i][0].category_name if res.handedness else "?"
        hands.append({"side": side, "points": pts, "tips": {n: pts[k] for n, k in FINGER_TIPS.items()}})
    return hands


def hand_numbers(hand):
    """6 numbers that describe a hand shape, whatever its size: how far each fingertip is from the wrist
    (thumb, index, middle, ring, pinky), and the gap between the thumb tip and the index knuckle,
    all measured in palm-lengths (wrist to middle-finger knuckle). Straight finger: about 1.8; bent: about 0.8."""
    p = hand["points"]
    palm = max(((p[0][0] - p[9][0]) ** 2 + (p[0][1] - p[9][1]) ** 2) ** 0.5, 1)
    numbers = []
    for tip in [4, 8, 12, 16, 20]:
        numbers.append(round(((p[tip][0] - p[0][0]) ** 2 + (p[tip][1] - p[0][1]) ** 2) ** 0.5 / palm, 3))
    numbers.append(round(((p[4][0] - p[5][0]) ** 2 + (p[4][1] - p[5][1]) ** 2) ** 0.5 / palm, 3))
    return numbers


GESTURES = {"Thumb_Up": "thumbs_up", "Thumb_Down": "thumbs_down", "Victory": "victory", "Open_Palm": "open_palm",
            "Closed_Fist": "fist", "Pointing_Up": "pointing_up", "ILoveYou": "i_love_you", "None": "none"}


def gesture(picture):
    """The clearest hand gesture: (name, score). Names: thumbs_up, thumbs_down, victory, open_palm, fist,
    pointing_up, i_love_you, or none."""
    res = _task("gesture").recognize(_mp(picture))
    best = ("none", 0.0)
    for g in res.gestures:
        name, score = GESTURES.get(g[0].category_name, "none"), round(g[0].score, 2)
        if name != "none" and score > best[1]:
            best = (name, score)
    return best


BODY_POINTS = {"nose": 0, "left_eye": 2, "right_eye": 5, "left_shoulder": 11, "right_shoulder": 12,
               "left_elbow": 13, "right_elbow": 14, "left_wrist": 15, "right_wrist": 16, "left_hip": 23,
               "right_hip": 24, "left_knee": 25, "right_knee": 26, "left_ankle": 27, "right_ankle": 28}


def find_pose(picture):
    """One person's body points, or None: a dictionary name -> (x, y, visible), visible from 0 to 1.
    Names: nose, left/right eye, shoulder, elbow, wrist, hip, knee, ankle."""
    h, w = picture.shape[:2]
    res = _task("pose").detect(_mp(picture))
    if not res.pose_landmarks:
        return None
    marks = res.pose_landmarks[0]
    return {name: (int(marks[n].x * w), int(marks[n].y * h), round(marks[n].visibility or 0, 2))
            for name, n in BODY_POINTS.items()}


POSE_FEATURES = ["left_wrist", "right_wrist", "left_elbow", "right_elbow", "left_hip", "right_hip"]


def pose_numbers(body):
    """12 numbers that describe a pose, whatever your size or where you stand:
    each wrist, elbow and hip measured from the middle of your shoulders, in shoulder-widths."""
    cx = (body["left_shoulder"][0] + body["right_shoulder"][0]) / 2
    cy = (body["left_shoulder"][1] + body["right_shoulder"][1]) / 2
    width = max(abs(body["left_shoulder"][0] - body["right_shoulder"][0]), 1)
    numbers = []
    for name in POSE_FEATURES:
        numbers.append(round((body[name][0] - cx) / width, 3))
        numbers.append(round((body[name][1] - cy) / width, 3))
    return numbers


def person_mask(picture):
    """A black-and-white picture: 255 where a person is, 0 for the background (soft edges in between)."""
    res = _task("mask").segment(_mp(picture))
    conf = res.confidence_masks[0].numpy_view()
    conf = np.squeeze(conf)
    return (conf * 255).astype(np.uint8)


def embed(picture):
    """1024 numbers that describe what the picture looks like. Similar pictures give similar numbers."""
    res = _task("embed").embed(_mp(picture))
    return [float(v) for v in res.embeddings[0].embedding]


# ------------------------------------------------------------------ the local AI (Ollama)
def ai_ready():
    """True if the local AI (Ollama) is running."""
    try:
        urllib.request.urlopen(OLLAMA_URL + "/api/tags", timeout=3)
        return True
    except OSError:
        return False


def ask_ai(question, picture=None, model="moondream", want_json=False, timeout=300):
    """Ask the local AI a question, optionally about a picture. Returns its answer as text
    (or a dictionary with want_json=True, or with want_json = a JSON schema the answer must follow).
    Returns None if the AI is not running or does not answer."""
    body = {"model": model, "prompt": question, "stream": False, "options": {"temperature": 0.2, "seed": 7}}   # repeatable answers
    if picture is not None:
        small = picture
        if max(picture.shape[:2]) > 640:                      # smaller picture = much faster answer
            k = 640 / max(picture.shape[:2])
            small = cv2.resize(picture, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        ok, jpg = cv2.imencode(".jpg", small, [cv2.IMWRITE_JPEG_QUALITY, 85])
        import base64
        body["images"] = [base64.b64encode(jpg.tobytes()).decode()]
    if want_json:
        body["format"] = want_json if isinstance(want_json, dict) else "json"   # a dict = a JSON schema to follow
    req = urllib.request.Request(OLLAMA_URL + "/api/generate", json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    try:
        answer = json.loads(urllib.request.urlopen(req, timeout=timeout).read())["response"].strip()
    except OSError as error:
        print(f"(the local AI did not answer: {error}; start it with  make ai)", flush=True)
        return None
    if want_json:
        try:
            return json.loads(answer)
        except ValueError:
            return None
    return answer


def ask_ai_tools(question, tools, model="qwen2.5:3b", timeout=180):
    """Give the local AI some tools and a request. tools: a list of dictionaries
    {"name": ..., "description": ..., "inputs": {input name: description}}.
    Returns the tool calls the AI wants: a list of (tool name, {input: value}). Empty if it just answered."""
    schema = []
    for t in tools:
        props = {}
        for name, text in t.get("inputs", {}).items():
            props[name] = {"type": "string", "description": text}
        schema.append({"type": "function", "function": {"name": t["name"], "description": t["description"],
                       "parameters": {"type": "object", "properties": props, "required": list(props)}}})
    body = {"model": model, "stream": False, "tools": schema, "options": {"temperature": 0},
            "messages": [{"role": "system", "content": "You control a photo booth. Use the tools to do what the user asks."},
                         {"role": "user", "content": question}]}
    req = urllib.request.Request(OLLAMA_URL + "/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        message = json.loads(urllib.request.urlopen(req, timeout=timeout).read())["message"]
    except OSError as error:
        print(f"(the local AI did not answer: {error}; start it with  make ai)", flush=True)
        return []
    calls = []
    for call in message.get("tool_calls") or []:
        calls.append((call["function"]["name"], call["function"].get("arguments") or {}))
    return calls


def ask_router(question, picture=None, group="vision-fast", timeout=180):
    """Ask through the AI router. group = which kind of model: vision-private (never leaves the Pi),
    vision-fast (cheap cloud, falls back to local) ... Returns (answer, model that answered), or (None, error)."""
    content = [{"type": "text", "text": question}]
    if picture is not None:
        import base64
        ok, jpg = cv2.imencode(".jpg", picture, [cv2.IMWRITE_JPEG_QUALITY, 85])
        content.append({"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(jpg.tobytes()).decode()}})
    body = {"model": group, "messages": [{"role": "user", "content": content}], "max_tokens": 200}
    headers = {"Content-Type": "application/json", "Authorization": "Bearer " + os.environ.get("ROUTER_KEY", "")}
    req = urllib.request.Request(ROUTER_URL + "/v1/chat/completions", json.dumps(body).encode(), headers)
    try:
        reply = json.loads(urllib.request.urlopen(req, timeout=timeout).read())
        return reply["choices"][0]["message"]["content"].strip(), reply.get("model", "?")
    except OSError as error:
        return None, str(error)


def router_ready():
    try:
        urllib.request.urlopen(ROUTER_URL + "/health/liveliness", timeout=3)
        return True
    except OSError:
        return False


def mcp_call(url, tool=None, inputs=None):
    """Talk to an MCP server. With a tool name: call it and return its answer.
    Without: return the list of its tool names."""
    import asyncio

    from mcp import Client

    async def talk():
        async with Client(url, read_timeout_seconds=120) as client:
            if tool is None:
                listed = await client.list_tools()
                return [t.name for t in listed.tools]
            result = await client.call_tool(tool, inputs or {})
            if result.structured_content and set(result.structured_content) == {"result"}:
                return result.structured_content["result"]
            return " ".join(getattr(c, "text", "") for c in result.content)
    return asyncio.run(talk())


# ------------------------------------------------------------------ the sensor kit (gpiozero), or pretend parts
class _Pretend:
    """Stands in for a part when there is no Pi or no part: it prints what the part would do."""

    def __init__(self, what, pin):
        self.what, self.pin, self.value, self.angle = what, pin, 0, 0
        self.is_pressed = False

    def on(self):
        self.value = 1

    def off(self):
        self.value = 0

    def beep(self, on_time=0.1, off_time=0.1, n=1):
        print(f"[{self.what} {self.pin}] beep x{n}", flush=True)

    @property
    def motion_detected(self):
        """A pretend motion sensor in a test: someone comes and goes (on for 2 s, off for 2 s)."""
        return self.what == "motion sensor" and _state["test"] and _state["frame_no"] % 60 > 30


def _gpio(maker, what, pin):
    if _state["test"]:
        return _Pretend(what, pin)
    try:
        import gpiozero
        return getattr(gpiozero, maker)(pin)
    except Exception as error:  # noqa: BLE001 - no Pi, no pin access: carry on with a pretend part
        print(f"({what} on pin {pin} not available: {type(error).__name__}; pretending)", flush=True)
        return _Pretend(what, pin)


def led(pin):
    """An LED (or LED-ring flash) on a GPIO pin: .on(), .off()."""
    return _gpio("LED", "led", pin)


def buzzer(pin):
    """A buzzer: .on(), .off(), .beep(on_time, off_time, n)."""
    return _gpio("Buzzer", "buzzer", pin)


def push_button(pin):
    """A real push button: .is_pressed is True while it is held down."""
    return _gpio("Button", "button", pin)


def motion_sensor(pin):
    """A PIR motion sensor: .motion_detected is True while something warm moves in front of it."""
    if _state["test"]:
        return _Pretend("motion sensor", pin)
    try:
        import gpiozero
        return gpiozero.MotionSensor(pin)
    except Exception as error:  # noqa: BLE001
        print(f"(motion sensor on pin {pin} not available: {type(error).__name__}; pretending)", flush=True)
        return _Pretend("motion sensor", pin)


def servo(pin):
    """A servo motor: set .angle from -90 to 90 degrees. Hobby servos like the SG90 need pulses from
    0.5 ms (-90) to 2.5 ms (+90); gpiozero's default (1 to 2 ms) would only turn them about half as far."""
    if _state["test"]:
        return _Pretend("servo", pin)
    try:
        import gpiozero
        return gpiozero.AngularServo(pin, min_angle=-90, max_angle=90, min_pulse_width=0.0005, max_pulse_width=0.0025)
    except Exception as error:  # noqa: BLE001
        print(f"(servo on pin {pin} not available: {type(error).__name__}; pretending)", flush=True)
        return _Pretend("servo", pin)


# ------------------------------------------------------------------ examples for machine learning
def save_example(file, label, numbers):
    """Add one example (a label and its numbers) as a row to data/<file>.csv."""
    path = os.path.join(HERE, "data", file + ".csv")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", newline="") as f:
        csv.writer(f).writerow([label] + [round(float(v), 4) for v in numbers])


def load_examples(file):
    """All examples from data/<file>.csv: (numbers, labels), two lists of the same length."""
    path = os.path.join(HERE, "data", file + ".csv")
    if not os.path.exists(path):
        path = os.path.join(HERE, "testmedia", file + ".csv")   # ready-made examples
    numbers, labels = [], []
    with open(path) as f:
        for row in csv.reader(f):
            if row:
                labels.append(row[0])
                numbers.append([float(v) for v in row[1:]])
    return numbers, labels
