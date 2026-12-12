"""
Cartoon and Sketch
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

# STEP 1: start
ev.start("Cartoon and sketch")

for frame in ev.frames(test="booth"):
    # STEP 2: cartoon, part one: smooth only between similar colours, so areas turn flat
    flat = frame
    for _ in range(3):
        flat = cv2.bilateralFilter(flat, 9, 75, 75)

    # STEP 3: cartoon, part two: black lines where a pixel is clearly darker than its neighbours
    grey = cv2.medianBlur(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), 5)
    lines = cv2.adaptiveThreshold(grey, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 4)
    cartoon = cv2.bitwise_and(flat, flat, mask=lines)

    # STEP 4: pencil sketch: divide the grey picture by a blurred, inverted copy of itself
    plain = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    soft = cv2.GaussianBlur(255 - plain, (21, 21), 0)
    sketch = cv2.cvtColor(cv2.divide(plain, 255 - soft, scale=256), cv2.COLOR_GRAY2BGR)

    ev.show(cartoon if ev.choice("art", ["cartoon", "pencil sketch"]) == "cartoon" else sketch, "art")

print("saved the cartoon and the pencil sketch")
ev.save(np.hstack([frame, cartoon]), "cartoon")
ev.save(np.hstack([frame, sketch]), "sketch")
