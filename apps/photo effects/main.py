"""Photo Effects: one live app that combines the repo's photo mini projects."""
import time

import cv2
import numpy as np

import os as _os, sys as _sys
_APP = _os.path.dirname(_os.path.abspath(__file__))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_APP)))   # camera_utils.py is at the repo root
import camera_utils as ev
ev.HERE = _APP

APP = "Photo Effects"
MODES = ["normal", "colour pop", "hue shift", "cartoon", "sketch", "vintage",
         "blur", "sharpen", "invisibility cloak", "booth frame"]
HUES = {"red": [(0, 10), (170, 179)], "orange": [(10, 22)], "yellow": [(22, 35)],
        "green": [(35, 85)], "blue": [(90, 130)], "purple": [(130, 160)]}
SHARPEN = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], np.float32)
SEPIA = np.array([[0.131, 0.534, 0.272], [0.168, 0.686, 0.349], [0.189, 0.769, 0.393]])
TEAL, WHITE, AMBER = (142, 159, 14), (255, 255, 255), (45, 155, 232)

# STEP 1: start once; state for the cloak (room learning) and the save countdown
ev.start(APP)
room = None            # the learned empty room, or None
empty = []             # frames collected while learning the room
learning = 0.0         # ev.now() when learning started, 0 when not learning
count_at = 0.0         # ev.now() when the countdown started, 0 when not counting

# STEP 2: the main loop (the colour-pop test picture, or the camera)
for frame in ev.frames(test="candies"):
    clean = frame.copy()                        # the picture with no writing on it, for saving
    h, w = clean.shape[:2]
    mode = ev.choice("mode", MODES)
    save_pressed = ev.button("save photo")      # both buttons are asked about every frame
    learn_pressed = ev.button("learn room")

    # STEP 3: invisibility cloak: learn the empty room, then show it where the red cloth is
    if mode == "invisibility cloak":
        if learn_pressed:
            empty, room, learning = [], None, ev.now()
        if learning and len(empty) < 30:
            empty.append(clean.copy())
        elif learning:
            room = np.median(np.array(empty), axis=0).astype(np.uint8)
            learning = 0
        if learning:
            ev.write(frame, f"learning the room: {len(empty)}/30 - step away", 20, 40, 0.8)
        elif room is None:
            ev.write(frame, "press 'learn room' first", 20, 40, 0.8)
        else:
            hsv = cv2.cvtColor(clean, cv2.COLOR_BGR2HSV)
            red = cv2.bitwise_or(cv2.inRange(hsv, (0, 170, 40), (6, 255, 255)),
                                 cv2.inRange(hsv, (165, 170, 40), (179, 255, 255)))
            red = cv2.dilate(red, np.ones((7, 7), np.uint8))
            if np.any(red) and np.any(red == 0):
                gain = np.median(clean[red == 0][::50] / (room[red == 0][::50] + 1.0), axis=0)
                out = clean.copy()
                out[red > 0] = np.clip(room[red > 0] * gain, 0, 255).astype(np.uint8)
                frame = out
            else:
                ev.write(frame, "no red cloth found", 20, 40, 0.8)

    # STEP 4: the picture effects; only the chosen mode runs
    if mode == "colour pop":
        colour = ev.choice("keep colour", ["red", "yellow", "green", "blue", "orange", "purple"])
        hsv = cv2.cvtColor(clean, cv2.COLOR_BGR2HSV)
        mask = np.zeros(clean.shape[:2], np.uint8)
        for low, high in HUES[colour]:
            mask = cv2.bitwise_or(mask, cv2.inRange(hsv, (low, 80, 50), (high, 255, 255)))
        grey = cv2.cvtColor(cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        frame = grey.copy()
        frame[mask > 0] = clean[mask > 0]
        ev.write(frame, f"{colour}: {100 * np.count_nonzero(mask) / mask.size:.1f} %", 20, 40, 0.8)
    elif mode == "hue shift":
        shift = ev.slider("hue shift", 60, 0, 179)
        strength = ev.slider("saturation x", 1.0, 0.0, 2.0)
        hue, sat, val = cv2.split(cv2.cvtColor(clean, cv2.COLOR_BGR2HSV))
        hue = ((hue.astype(np.int32) + shift) % 180).astype(np.uint8)
        sat = np.clip(sat * strength, 0, 255).astype(np.uint8)
        frame = cv2.cvtColor(cv2.merge([hue, sat, val]), cv2.COLOR_HSV2BGR)
    elif mode == "cartoon":
        flat = clean
        for _ in range(3):
            flat = cv2.bilateralFilter(flat, 9, 75, 75)
        grey = cv2.medianBlur(cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY), 5)
        lines = cv2.adaptiveThreshold(grey, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 4)
        frame = cv2.bitwise_and(flat, flat, mask=lines)
    elif mode == "sketch":
        plain = cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY)
        soft = cv2.GaussianBlur(255 - plain, (21, 21), 0)
        frame = cv2.cvtColor(cv2.divide(plain, 255 - soft, scale=256), cv2.COLOR_GRAY2BGR)
    elif mode == "vintage":
        strength = ev.slider("vignette", 0.6, 0.0, 1.0)
        old = cv2.transform(clean, SEPIA)
        mask = cv2.getGaussianKernel(h, h / 2) @ cv2.getGaussianKernel(w, w / 2).T
        mask = 1 - strength + strength * mask / mask.max()
        old = old * mask[:, :, None] + np.random.normal(0, 8, old.shape)
        frame = np.clip(old, 0, 255).astype(np.uint8)
    elif mode == "blur":
        size = ev.slider("blur size", 15, 1, 51)
        frame = cv2.GaussianBlur(clean, (size + 1 if size % 2 == 0 else size,) * 2, 0)
    elif mode == "sharpen":
        frame = cv2.filter2D(clean, -1, SHARPEN)
    elif mode == "booth frame":
        frame = clean.copy()
        cv2.rectangle(frame, (0, 0), (w - 1, h - 1), TEAL, 24)
        cv2.rectangle(frame, (0, h - 70), (w, h), TEAL, -1)
        cv2.putText(frame, APP.upper(), (30, h - 25), cv2.FONT_HERSHEY_DUPLEX, 1.1, WHITE, 2, cv2.LINE_AA)
        cv2.putText(frame, time.strftime("%d %b %Y  %H:%M"), (w - 270, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, WHITE, 2, cv2.LINE_AA)
        cv2.circle(frame, (60, 60), 26, AMBER, -1, cv2.LINE_AA)
        cv2.circle(frame, (60, 60), 12, WHITE, -1, cv2.LINE_AA)
        cv2.line(frame, (95, 60), (180, 60), AMBER, 4)
    # else: normal, the picture stays as it is

    # STEP 5: save photo: a 3-2-1 countdown, then save the finished picture and flash white
    if save_pressed and not count_at:
        count_at = ev.now()
    if count_at:
        left = 3 - (ev.now() - count_at)
        if left > 0:
            ev.write(frame, str(int(left) + 1), w // 2 - 40, h // 2, 5.0, (40, 200, 255))
        else:
            print("saved", ev.save_photo(frame, APP))
            frame = np.full(frame.shape, 255, np.uint8)
            count_at = 0

    # STEP 6: show the result in the browser view
    ev.show(frame, APP)

print(f"last mode: {mode}; photos saved go to data/photos")
