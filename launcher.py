"""Menu page that runs any mini project on the Pi and shows its camera view.

    python launcher.py                 # then open http://<pi-address>:8000
    python launcher.py --app-args "--source recording.mp4"   # feed a file, no camera

Start the camera server first (see a topic README). One mini project runs at a time.
"""
import argparse, json, os, shlex, signal, socket, subprocess, sys, threading, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJECTS = json.load(open(os.path.join(ROOT, "projects.json"), encoding="utf8"))
BY_FOLDER = {p["folder"]: p for p in PROJECTS}
VIEW_PORT = int(os.environ.get("EV_PORT", 8080))   # the port every mini project's viewer uses

state = {"proc": None, "folder": None, "log": []}
lock = threading.Lock()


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
    topic = folder.split("/")[0]
    cmd = shlex.split(proj["run"])
    cmd[0] = sys.executable
    # the run line is relative to the topic folder, so run it from there
    env = dict(os.environ, PYTHONUNBUFFERED="1")
    with lock:
        stop()
        state["log"] = []
        state["proc"] = subprocess.Popen(cmd + extra, cwd=os.path.join(ROOT, topic), env=env,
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
        n = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return self.send(400, {"error": "bad json"})
        if self.path == "/api/run":
            if data.get("folder") not in BY_FOLDER:
                return self.send(400, {"error": "unknown project"})
            start(data["folder"], self.extra)
            return self.send(200, status())
        if self.path == "/api/stop":
            with lock:
                stop()
            return self.send(200, status())
        self.send(404, {"error": "not found"})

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
