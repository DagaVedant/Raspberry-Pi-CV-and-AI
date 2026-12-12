"""
Line Crossing Counter
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the background model learns what is "not moving"
ev.start("People counter")
background = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=40, detectShadows=False)
LINE_Y = 240
last_centres = []
down, up = 0, 0

for frame in ev.frames(test="crossing", loop=False):
    # STEP 2: the moving blobs and their centres
    mask = background.apply(frame)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    centres = []
    for c in contours:
        if cv2.contourArea(c) > 400:
            x, y, w, h = cv2.boundingRect(c)
            centres.append((x + w // 2, y + h // 2))

    # STEP 3: match each centre to the nearest centre in the last picture; did it cross the line?
    for cx, cy in centres:
        for px, py in last_centres:
            if abs(cx - px) < 40 and abs(cy - py) < 40:          # close enough: the same person
                if py < LINE_Y <= cy:
                    down = down + 1
                elif py >= LINE_Y > cy:
                    up = up + 1
        cv2.circle(frame, (cx, cy), 6, (0, 0, 255), -1)
    last_centres = centres

    # STEP 4: draw the line and the counts
    cv2.line(frame, (0, LINE_Y), (frame.shape[1], LINE_Y), (0, 200, 255), 3)
    ev.write(frame, f"down {down}   up {up}", 20, 40)
    ev.show(frame, "people counter")

print(f"crossed down: {down}, crossed up: {up}")
ev.save(frame, "people_counter")
