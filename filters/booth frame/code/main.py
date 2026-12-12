"""
Booth Frame
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import time

import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; colours are (Blue, Green, Red)
ev.start("Booth frame")
TEAL = (142, 159, 14)
WHITE = (255, 255, 255)
AMBER = (45, 155, 232)

for frame in ev.frames(test="booth"):
    h, w = frame.shape[0], frame.shape[1]

    # STEP 2: a thick border: a rectangle with line thickness 24
    cv2.rectangle(frame, (0, 0), (w - 1, h - 1), TEAL, 24)

    # STEP 3: a filled banner at the bottom (thickness -1 = filled) with text on it
    cv2.rectangle(frame, (0, h - 70), (w, h), TEAL, -1)
    cv2.putText(frame, "SCIENCE FAIR 2026", (30, h - 25), cv2.FONT_HERSHEY_DUPLEX, 1.1, WHITE, 2, cv2.LINE_AA)

    # STEP 4: the date and time, from the computer's clock
    stamp = time.strftime("%d %b %Y  %H:%M")
    cv2.putText(frame, stamp, (w - 270, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, WHITE, 2, cv2.LINE_AA)

    # STEP 5: a logo: two circles and a line
    cv2.circle(frame, (60, 60), 26, AMBER, -1, cv2.LINE_AA)
    cv2.circle(frame, (60, 60), 12, WHITE, -1, cv2.LINE_AA)
    cv2.line(frame, (95, 60), (180, 60), AMBER, 4, cv2.LINE_AA)
    ev.show(frame, "booth frame")

print(f"frame size {w} x {h}, banner from y = {h - 70} to {h}")
ev.save(frame, "booth_frame")
