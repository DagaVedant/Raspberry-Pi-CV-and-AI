"""Menu page that runs any mini project on the Pi and shows its camera view.

    python launcher.py                 # then open http://<pi-address>:8000
    python launcher.py --app-args "--source recording.mp4"   # feed a file, no camera

Start the camera server first (see the main README). One mini project runs at a time.
"""
import argparse, json, os, shlex, signal, socket, subprocess, sys, threading, time, urllib.parse
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJECTS = json.load(open(os.path.join(ROOT, "projects.json"), encoding="utf8"))
BY_FOLDER = {p["folder"]: p for p in PROJECTS}
VIEW_PORT = int(os.environ.get("EV_PORT", 8080))   # the port every mini project's viewer uses

state = {"proc": None, "folder": None, "log": []}
lock = threading.Lock()
MAX_BODY = 4096


def read_json(handler):
    raw = handler.headers.get("Content-Length") or "0"
    try:
        n = int(raw)
    except ValueError:
        return None, (400, {"error": "bad content length"})
    if n < 0:
        return None, (400, {"error": "bad content length"})
    if n > MAX_BODY:
        return None, (413, {"error": "body too large"})
    ctype = handler.headers.get("Content-Type", "").split(";")[0].strip().lower()
    if ctype != "application/json":
        return None, (415, {"error": "expected application/json"})
    origin = handler.headers.get("Origin")
    if origin and urllib.parse.urlsplit(origin).netloc != handler.headers.get("Host", ""):
        return None, (403, {"error": "cross-origin request"})
    try:
        data = json.loads(handler.rfile.read(n) or b"{}")
    except ValueError:
        return None, (400, {"error": "bad json"})
    if not isinstance(data, dict):
        return None, (400, {"error": "json object expected"})
    return data, None


def port_open(port):
    with socket.socket() as s:
        s.settimeout(0.3)
        return s.connect_ex(("127.0.0.1", port)) == 0


def pump(proc):
    for line in iter(proc.stdout.readline, b""):
        state["log"] = (state["log"] + [line.decode("utf8", "replace").rstrip()])[-60:]


def stop():
    p = state["proc"]
    if p and p.poll() is None:
        p.terminate()
        try:
            p.wait(4)
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()
    state["proc"] = state["folder"] = None
    for _ in range(20):          # wait for the viewer port to be released
        if not port_open(VIEW_PORT):
            break
        time.sleep(0.2)


def start(folder, extra):
    proj = BY_FOLDER[folder]
    cmd = shlex.split(proj["run"])
    cmd[0] = sys.executable
    # the run line is relative to the repo root, so run it from there
    env = dict(os.environ, PYTHONUNBUFFERED="1")
    with lock:
        stop()
        state["log"] = []
        state["proc"] = subprocess.Popen(cmd + extra, cwd=ROOT, env=env,
                                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        state["folder"] = folder
        threading.Thread(target=pump, args=(state["proc"],), daemon=True).start()


def status():
    p = state["proc"]
    running = bool(p and p.poll() is None)
    return {"folder": state["folder"], "running": running, "exit": None if running or not p else p.returncode,
            "ready": running and port_open(VIEW_PORT), "viewPort": VIEW_PORT, "log": state["log"][-12:]}


class H(BaseHTTPRequestHandler):
    extra = []

    def send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            return self.send(200, open(os.path.join(ROOT, "launcher", "index.html"), "rb").read(), "text/html; charset=utf-8")
        if self.path == "/api/projects":
            return self.send(200, PROJECTS)
        if self.path == "/api/status":
            return self.send(200, status())
        self.send(404, {"error": "not found"})

    def do_POST(self):
        if self.path not in ("/api/run", "/api/stop"):
            return self.send(404, {"error": "not found"})
        data, err = read_json(self)
        if err:
            return self.send(*err)
        if self.path == "/api/run":
            folder = data.get("folder")
            if not isinstance(folder, str) or folder not in BY_FOLDER:
                return self.send(400, {"error": "unknown project"})
            try:
                start(folder, self.extra)
            except OSError:
                return self.send(500, {"error": "could not start project"})
            return self.send(200, status())
        with lock:
            stop()
        return self.send(200, status())

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--app-args", default="", help="extra arguments passed to every mini project")
    a = ap.parse_args()
    H.extra = shlex.split(a.app_args)
    srv = ThreadingHTTPServer(("0.0.0.0", a.port), H)
    signal.signal(signal.SIGTERM, lambda *_: (stop(), sys.exit(0)))
    print(f"Launcher on http://0.0.0.0:{a.port}  ({len(PROJECTS)} mini projects)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        stop()
