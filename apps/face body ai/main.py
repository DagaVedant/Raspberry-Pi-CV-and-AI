"""Face and Body: the six face and body mini projects in one live app, picked on the web page."""
import math
import os

import cv2

import os as _os, sys as _sys
_APP = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.dirname(_os.path.dirname(_APP))
_sys.path.insert(0, _ROOT)   # camera_utils.py is at the repo root
import camera_utils as ev
ev.HERE = _APP

MODES = ["auto framing", "face stickers", "smile shutter", "blink and smile counter",
         "gesture shutter", "prop detector"]
PROPS = ["cup", "cell phone", "sports ball", "book", "teddy bear", "bottle", "umbrella", "backpack"]
FILTERS = ["none", "grey", "warm", "cool"]


# STEP 0: a sticker loaded from the face stickers project's testmedia folder
def sticker(picture, name, x, y, width):
    art = cv2.imread(os.path.join(_ROOT, "filters", "face stickers", "testmedia", "stickers", f"{name}.png"), cv2.IMREAD_UNCHANGED)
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
    alpha = part[:, :, 3:4].astype("float32") / 255
    region = picture[ya:yb, xa:xb].astype("float32")
    picture[ya:yb, xa:xb] = (alpha * part[:, :, :3] + (1 - alpha) * region).astype("uint8")
    return picture


# STEP 1: start; sticker and model paths are relative to this folder
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ev.start("Face and Body")

# STEP 2: shared state; the YOLO model loads on the first prop detector frame, not before
look_x, look_y, zoom = 320.0, 240.0, 1.0              # auto framing: where the crop looks
photos, smiling_for, blinks, smiles = 0, 0, 0, 0
eyes_closed, was_smiling = False, False
held_name, held_for, filter_no = "none", 0, 0         # gesture shutter
prop_totals, yolo = {}, None

for frame in ev.frames(test="people"):
    # STEP 3: the web page controls; both buttons are polled EVERY frame
    mode = ev.choice("mode", MODES)
    save = ev.button("save photo")
    if ev.button("reset"):
        photos, smiling_for, blinks, smiles, prop_totals = 0, 0, 0, 0, {}
    h, w = frame.shape[:2]

    if mode == "auto framing":
        # STEP 4: aim at the first face, or zoom back out when nobody is found
        faces = ev.find_faces(frame)
        tx, ty, tz = w / 2, h / 2, 1.0
        if faces:
            tx, ty = faces[0]["x"] + faces[0]["w"] / 2, faces[0]["y"] + faces[0]["h"] / 2
            tz = min(2.5, max(1.0, h / (3 * faces[0]["h"])))
        look_x += 0.1 * (tx - look_x)                 # move 10 % each picture: smooth, not jumpy
        look_y += 0.1 * (ty - look_y)
        zoom += 0.1 * (tz - zoom)
        cw, ch = int(w / zoom), int(h / zoom)
        left = int(min(max(look_x - cw / 2, 0), w - cw))
        top = int(min(max(look_y - ch / 2, 0), h - ch))
        frame = cv2.resize(frame[top:top + ch, left:left + cw], (w, h))
    elif mode == "face stickers":
        # STEP 5: stickers follow each face's eyes; no face -> the plain frame just shows
        look = ev.choice("sticker", ["sunglasses", "party hat", "crown", "everything"])
        for face in ev.find_faces(frame):
            rx, ry = face["right_eye"]
            lx, ly = face["left_eye"]
            mid_x, gap = (rx + lx) / 2, math.hypot(lx - rx, ly - ry)
            if look in ("sunglasses", "everything"):
                sticker(frame, "sunglasses", mid_x, (ry + ly) / 2, gap * 2.4)
            if look in ("party hat", "everything"):
                sticker(frame, "party_hat", mid_x, face["y"] - face["h"] * 0.55, face["w"] * 0.65)
            if look == "crown":
                sticker(frame, "crown", mid_x, face["y"] - face["h"] * 0.15, face["w"] * 1.1)
    elif mode == "smile shutter":
        # STEP 6: limit from the slider; 5 pictures in a row of everyone smiling -> one photo
        limit = ev.slider("smile needed", 0.5, 0.05, 0.95)
        faces = ev.face_details(frame)
        scores = [f["smile"] for f in faces]
        for f in faces:
            ev.write(frame, f"smile {f['smile']:.2f}", f["points"]["chin"][0] - 60, f["points"]["chin"][1] + 30, 0.7)
        smiling_for = smiling_for + 1 if scores and min(scores) >= limit else 0
        if smiling_for == 5:
            photos += 1
            ev.save_photo(frame, "smile")
        ev.write(frame, f"faces {len(faces)}  smiling for {smiling_for}", 20, 40, 0.8)
    elif mode == "blink and smile counter":
        # STEP 7: a blink starts when both eyes go open -> closed; smiles count the same way
        faces = ev.face_details(frame)
        if faces:
            face = faces[0]
            closed_now = face["blink_left"] > 0.5 and face["blink_right"] > 0.5
            blinks += 1 if closed_now and not eyes_closed else 0
            eyes_closed = closed_now
            smile_now = face["smile"] > 0.5
            smiles += 1 if smile_now and not was_smiling else 0
            was_smiling = smile_now
            ev.write(frame, f"eyes {face['blink_left']:.2f} {face['blink_right']:.2f}  smile {face['smile']:.2f}", 20, 80, 0.7)
        ev.write(frame, f"blinks {blinks}  smiles {smiles}", 20, 40)
    elif mode == "gesture shutter":
        # STEP 8: thumbs up held 8 pictures -> photo; victory cycles the filter
        name, sure = ev.gesture(frame)
        held_for = held_for + 1 if name == held_name else 1
        held_name = name
        if held_for == 8 and name == "thumbs_up":
            photos += 1
            ev.save_photo(frame, "gesture")
        if held_for == 8 and name == "victory":
            filter_no = (filter_no + 1) % len(FILTERS)
        if FILTERS[filter_no] == "grey":
            frame = cv2.cvtColor(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        elif FILTERS[filter_no] == "warm":
            frame = cv2.add(frame, (0, 15, 40, 0))
        elif FILTERS[filter_no] == "cool":
            frame = cv2.add(frame, (40, 10, 0, 0))
        ev.write(frame, f"{name} {sure:.2f}  filter: {FILTERS[filter_no]}", 15, 35, 0.8)
    else:
        # STEP 9: YOLO loads once; orange box + star for props, grey for everything else
        if yolo is None:
            from ultralytics import YOLO
            yolo = YOLO(os.path.join(_ROOT, "ai", "prop detector", "models", "yolo11n.pt"))
        result = yolo(frame, conf=0.4, verbose=False)[0]
        for box in result.boxes:
            obj = result.names[int(box.cls)]
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            prop_totals[obj] = prop_totals.get(obj, 0) + 1
            colour = (0, 200, 255) if obj in PROPS else (200, 200, 200)
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), colour, 2)
            ev.write(frame, f"{obj} {float(box.conf):.2f}", x1, y1 - 6, 0.6)
            if obj in PROPS:
                cv2.drawMarker(frame, (int((x1 + x2) / 2), int(y1) + 24), colour, cv2.MARKER_STAR, 36, 3)

    if save:
        photos += 1
        print(f"saved: {ev.save_photo(frame, 'photo')}")

    # STEP 10: one window, the mode name and the photo count on it
    ev.write(frame, f"{mode}   photos {photos}", 20, h - 20, 0.8)
    ev.show(frame, "face and body")
