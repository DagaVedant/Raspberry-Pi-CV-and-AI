"""Tracking: this repo's mini projects combined into one live app, driven by web
buttons from camera_utils: candy counter, shape naming, AR marker card, motion alarm,
line crossing counter, ghost trails, air painter.  Run:  python main.py  (camera on)"""
import os

import cv2
import numpy as np

import os as _os, sys as _sys
_APP = _os.path.dirname(_os.path.abspath(__file__))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_APP)))   # camera_utils.py is at the repo root
import camera_utils as ev
ev.HERE = _APP

HERE = os.path.dirname(os.path.abspath(__file__))
# copied from camera_utils.sticker: it re-reads the PNG every call and only looks in
# this folder's testmedia; the hat lives in ar-marker-card, so we load it once and paste
def put_sticker(picture, art, x, y, width):
    if art is None or width < 4: return picture
    h = max(1, int(art.shape[0] * width / art.shape[1]))
    art = cv2.resize(art, (int(width), h), interpolation=cv2.INTER_AREA)
    x0, y0 = int(x - width / 2), int(y - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(picture.shape[1], x0 + art.shape[1]), min(picture.shape[0], y0 + h)
    if xb <= xa or yb <= ya: return picture
    part = art[ya - y0:yb - y0, xa - x0:xb - x0]
    alpha = part[:, :, 3:4].astype(np.float32) / 255
    picture[ya:yb, xa:xb] = (alpha * part[:, :, :3] + (1 - alpha) * picture[ya:yb, xa:xb]).astype(np.uint8)

# STEP 1: load everything once before the loop (hat, marker detector, background model)
ev.start("Tracking")
app = "tracking"
MODES = ["candy counter", "shape naming", "AR marker card", "motion alarm",
         "line crossing counter", "ghost trails", "air painter"]
COLOURS = {"red": ([(0, 10), (170, 179)], (0, 0, 255)), "yellow": ([(22, 35)], (0, 220, 255)),
           "green": ([(35, 85)], (0, 200, 0)), "blue": ([(95, 130)], (255, 120, 0))}
SHAPE_NAMES = {3: "triangle", 5: "pentagon", 6: "hexagon"}
hat = cv2.imread(os.path.join(os.path.dirname(os.path.dirname(HERE)), "filters", "ar marker card", "testmedia", "stickers", "party_hat.png"), cv2.IMREAD_UNCHANGED)
markers = cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50))
background = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=40, detectShadows=False)
last_mode, motion_prev, awake, wake_ups = None, None, False, 0
last_centres, down, up, ghost, canvas, pen = [], 0, 0, None, None, None
# STEP 2: one loop over the camera pictures; only the picked mode runs; both buttons polled every frame
for frame in ev.frames(test="crossing"):
    out = frame
    mode = ev.choice("mode", MODES)
    clear_drawing = ev.button("clear drawing")
    save = ev.button("save photo")
    if mode != last_mode:                            # fresh detection state when the mode changes
        last_mode, motion_prev, awake, last_centres, ghost, pen = mode, None, False, [], None, None

    if mode == "candy counter":                      # STEP 3: outline and count blobs of strong colours
        hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV)
        text = ""
        for name, (ranges, colour) in COLOURS.items():
            mask = np.zeros(out.shape[:2], np.uint8)
            for low, high in ranges:
                mask = cv2.bitwise_or(mask, cv2.inRange(hsv, (low, 100, 60), (high, 255, 255)))
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            blobs = [c for c in contours if cv2.contourArea(c) > 300]
            cv2.drawContours(out, blobs, -1, colour, 3); text = text + f"{name} {len(blobs)}  "
        ev.write(out, text, 15, 30, 0.8)
    elif mode == "shape naming":                     # STEP 4: name dark shapes by their corners
        grey = cv2.cvtColor(out, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(grey, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        found = []
        for c in contours:
            area = cv2.contourArea(c)
            if area < 1000: continue
            perimeter = cv2.arcLength(c, True)
            corners = len(cv2.approxPolyDP(c, 0.02 * perimeter, True))
            roundness = 4 * np.pi * area / (perimeter * perimeter)
            x, y, w, h = cv2.boundingRect(c)
            if roundness > 0.85 and corners > 6: name = "circle"
            elif corners == 4: name = "square" if 0.9 < w / h < 1.1 else "rectangle"
            else: name = SHAPE_NAMES.get(corners, f"{corners} corners")
            found.append(name); ev.write(out, name, x, y - 8, 0.7, (40, 40, 40))
        ev.write(out, ", ".join(sorted(found)) or "no shapes found", 15, 30, 0.8)
    elif mode == "AR marker card":                   # STEP 5: a party hat on every printed marker
        corners, ids, _ = markers.detectMarkers(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY))
        if ids is not None:
            ids = np.asarray(ids).reshape(-1)               # same on OpenCV 4 (N, 1, 1) and 5 (N)
            for k in range(len(ids)):
                pts = corners[k][0]
                cx, top, width = pts[:, 0].mean(), pts[:, 1].min(), np.linalg.norm(pts[0] - pts[1])
                put_sticker(out, hat, cx, top - width * 0.6, width * 1.1)
                cv2.polylines(out, [pts.astype(np.int32)], True, (0, 255, 0), 2)
                ev.write(out, f"marker {ids[k]}", cx - 50, top + width + 30, 0.7)
        else: ev.write(out, "no marker found", 15, 30)
    elif mode == "motion alarm":                     # STEP 6: moved pixels go red; wake-ups are counted
        grey = cv2.GaussianBlur(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY), (21, 21), 0)
        limit = ev.slider("alarm at (%)", 1.0, 0.1, 10.0)
        if motion_prev is not None:
            moved = cv2.absdiff(grey, motion_prev) > 25
            share = 100 * np.count_nonzero(moved) / moved.size
            if share > limit and not awake: wake_ups += 1; print(f"motion! {share:.1f} % moved", flush=True)
            awake = share > limit
            out[moved] = (0, 0, 255)
            ev.write(out, f"moved: {share:.1f} %   wake-ups: {wake_ups}", 20, 40, 0.9)
        motion_prev = grey
    elif mode == "line crossing counter":            # STEP 7: count blobs crossing the middle line
        line_y = out.shape[0] // 2
        mask = background.apply(out)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        boxes = [cv2.boundingRect(c) for c in contours if cv2.contourArea(c) > 400]
        centres = [(x + w // 2, y + h // 2) for x, y, w, h in boxes]
        for cx, cy in centres:
            for px, py in last_centres:
                if abs(cx - px) < 40 and abs(cy - py) < 40:               # same blob: did it cross?
                    if py < line_y <= cy: down = down + 1
                    elif py >= line_y > cy: up = up + 1
            cv2.circle(out, (cx, cy), 6, (0, 0, 255), -1)
        last_centres = centres
        cv2.line(out, (0, line_y), (out.shape[1], line_y), (0, 200, 255), 3)
        ev.write(out, f"down {down}   up {up}", 20, 40)
    elif mode == "ghost trails":                     # STEP 8: a fading memory of every picture
        picture = out.astype(np.float32)
        if ghost is None: ghost = picture.copy()
        fade = ev.slider("fade", 0.15, 0.02, 0.6)
        style = ev.choice("style", ["ghost", "light painting"])
        if style == "ghost": cv2.accumulateWeighted(picture, ghost, fade)
        else: ghost = np.maximum(ghost * (1 - fade / 4), picture)
        out = np.clip(ghost, 0, 255).astype(np.uint8)
    elif mode == "air painter":                      # STEP 9: a green blob drags a stroke on a canvas
        if canvas is None: canvas = np.zeros_like(out)
        if clear_drawing: canvas[:] = 0; pen = None
        mask = cv2.inRange(cv2.cvtColor(out, cv2.COLOR_BGR2HSV), (40, 120, 120), (80, 255, 255))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        blobs = [c for c in contours if cv2.contourArea(c) > 50]
        if blobs:
            m = cv2.moments(max(blobs, key=cv2.contourArea))
            if m["m00"] > 50:
                centre = (int(m["m10"] / m["m00"]), int(m["m01"] / m["m00"]))
                if pen is not None: cv2.line(canvas, pen, centre, (255, 255, 255), 18, cv2.LINE_AA)
                pen = centre
        else: pen = None                             # no pen in sight: end the stroke
        out = cv2.addWeighted(out, 1.0, canvas, 0.8, 0)
    ev.show(out, app)                                # STEP 10: show; the save button stores a photo
    if save: print("photo saved:", ev.save_photo(out, app), flush=True)

print(f"done: {wake_ups} wake-ups, crossed down {down}, up {up}", flush=True)