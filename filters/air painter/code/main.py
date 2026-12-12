"""
Air Painter
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
import numpy as np

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; a black canvas the same size as the camera picture
ev.start("Air painter")
canvas = None
last = None
points = 0

for frame in ev.frames(test="pen", loop=False):
    if canvas is None:
        canvas = np.zeros_like(frame)

    # STEP 2: find the green pen cap
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (40, 120, 120), (80, 255, 255))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # STEP 3: the biggest green blob's centre (moments: the average position of its pixels)
    if len(contours) > 0:
        biggest = max(contours, key=cv2.contourArea)
        m = cv2.moments(biggest)
        if m["m00"] > 50:
            centre = (int(m["m10"] / m["m00"]), int(m["m01"] / m["m00"]))
            if last is not None:
                cv2.line(canvas, last, centre, (255, 255, 255), 18, cv2.LINE_AA)
            last = centre
            points = points + 1
    if ev.button("clear"):
        canvas[:] = 0

    # STEP 4: mix the drawing into the picture so you can see what you paint
    ev.show(cv2.addWeighted(frame, 1.0, canvas, 0.8, 0), "air painter")

print(f"painted {points} points")
cv2.imwrite("data/air_drawing.png", canvas)
ev.save(canvas, "air_drawing")
