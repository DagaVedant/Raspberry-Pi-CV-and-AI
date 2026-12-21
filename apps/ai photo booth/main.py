"""Photo Booth: one live app out of the mini projects. brain.py decides the states,
camera_utils drives the camera and the web buttons, filters dress the picture,
and a read-only QR gallery lets people take their photo home."""
import glob
import os
import socket
import threading

import cv2
import numpy as np
from flask import Flask, send_file

import brain
import os as _os, sys as _sys
_APP = _os.path.dirname(_os.path.abspath(__file__))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_APP)))   # camera_utils.py is at the repo root
import camera_utils as ev
ev.HERE = _APP

# STEP 1: start; the web view on 8080, the photo folder, the gallery address
ev.start("Photo Booth")
FILTERS = ["none", "grey", "warm", "cool", "vintage", "cartoon"]
PHOTOS = os.path.join(ev.HERE, "data", "photos")
ADDRESS = f"http://{os.environ.get('PI_HOSTNAME', socket.gethostname())}.local:8081"


# STEP 2: the six filters, plain OpenCV
def apply_filter(picture, name):
    if name == "grey":
        return cv2.cvtColor(cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    out = picture.astype(np.int16)
    if name == "warm":
        out[:, :, 2] += 30                              # more red, less blue
        out[:, :, 0] -= 20
    elif name == "cool":
        out[:, :, 0] += 30                              # more blue, less red
        out[:, :, 2] -= 20
    elif name == "vintage":
        out = (out.astype(np.float32) * 0.75 + 30).astype(np.int16)      # faded
        out[:, :, 2] = (out[:, :, 2] * 1.15).astype(np.int16)            # yellowed
        out[:, :, 0] = (out[:, :, 0] * 0.85).astype(np.int16)
    elif name == "cartoon":
        smooth = cv2.bilateralFilter(picture, 9, 60, 60)
        edges = cv2.dilate(cv2.Canny(smooth, 60, 140), np.ones((2, 2), np.uint8))
        smooth[edges > 0] = 0
        return smooth
    return np.clip(out, 0, 255).astype(np.uint8)


# STEP 3: the read-only QR gallery on port 8081 (a daemon thread; never started in a test)
app = Flask(__name__)


def make_qr(text, path):
    qr = cv2.QRCodeEncoder.create().encode(text)
    cv2.imwrite(path, cv2.resize(qr, (180, 180), interpolation=cv2.INTER_NEAREST))


@app.route("/")
def gallery():
    html = "<h1>Photo Booth</h1><p>Scan a code to take your photo home.</p>"
    newest = sorted(glob.glob(os.path.join(PHOTOS, "*.jpg")), reverse=True)[:20]
    for path in newest:
        name = os.path.basename(path)
        make_qr(f"{ADDRESS}/photo/{name}", os.path.join(PHOTOS, "qr_" + name[:-4] + ".png"))
        html += f'<p><img src="/photo/{name}" width="240"><img src="/qr/{name}"></p>'
    return html


@app.route("/photo/<name>")
def photo(name):
    return send_file(os.path.join(PHOTOS, os.path.basename(name)))


@app.route("/qr/<name>")
def qr(name):
    return send_file(os.path.join(PHOTOS, "qr_" + os.path.basename(name)[:-4] + ".png"))


if not ev.is_test():
    os.makedirs(PHOTOS, exist_ok=True)
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=8081, use_reloader=False), daemon=True).start()
    print(f"gallery with QR codes: {ADDRESS}", flush=True)


# STEP 4: the live loop: sense, ask the brain, act, show
state, since = "IDLE", ev.now()
last_photo, last_seen, prev_small = None, 0.0, None
for frame in ev.frames(test="hands"):
    now = ev.now()

    # STEP 5: the web controls (asked every frame) and the senses
    filt = ev.choice("filter", FILTERS)
    small = cv2.cvtColor(cv2.resize(frame, (96, 72)), cv2.COLOR_BGR2GRAY)
    motion = prev_small is not None and float(np.mean(cv2.absdiff(small, prev_small))) > 6.0
    prev_small = small
    faces = ev.find_faces(frame)                        # an empty list when nobody is there: that is fine
    if faces:
        last_seen = now
    sensed = {"motion": motion, "person": bool(faces), "gesture": ev.gesture(frame)[0],
              "button": ev.button("take photo"), "nobody_for": now - last_seen}

    # STEP 6: the brain decides every change; print each one
    new_state, action = brain.next_state(state, now - since, sensed)
    if new_state != state:
        print(f"{state} -> {new_state}   {action}", flush=True)
        state, since = new_state, now
    if action == "take photo":
        last_photo = apply_filter(frame, filt)          # clean picture: filter only, no overlay text
        print("saved " + ev.save_photo(last_photo, "booth"), flush=True)

    # STEP 7: the saved photo during SHARE, the live filtered view otherwise
    if state == "SHARE" and last_photo is not None:
        view = last_photo
    else:
        view = apply_filter(frame, filt)
        for face in faces:
            x, y, w, h = face["x"], face["y"], face["w"], face["h"]
            cv2.rectangle(view, (x, y), (x + w, y + h), (120, 220, 60), 2)
        if state == "COUNTDOWN":
            ev.write(view, f"photo in {max(3 - int(now - since), 0)}", 20, 60, 1.4)
        elif state == "IDLE":
            ev.write(view, "Photo Booth: step up!", 20, 60, 1.1)   # the attract screen
        elif state == "READY":
            ev.write(view, "thumbs up or press take photo", 20, 60, 0.9)
    ev.show(view, "booth")
