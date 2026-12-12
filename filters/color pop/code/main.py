"""
Color Pop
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

# STEP 1: start; hue ranges (OpenCV hue = degrees / 2). Red sits at both ends of the colour wheel
ev.start("Colour pop")
HUES = {"red": [(0, 10), (170, 179)], "orange": [(10, 22)], "yellow": [(22, 35)],
        "green": [(35, 85)], "blue": [(90, 130)], "purple": [(130, 160)]}

for frame in ev.frames(test="candies"):
    # STEP 2: which colour to keep?
    colour = ev.choice("keep colour", ["red", "yellow", "green", "blue", "orange", "purple"])

    # STEP 3: the mask: pixels whose hue is in the range AND are colourful enough (saturation > 80)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = np.zeros(frame.shape[:2], np.uint8)
    for low, high in HUES[colour]:
        part = cv2.inRange(hsv, (low, 80, 50), (high, 255, 255))
        mask = cv2.bitwise_or(mask, part)

    # STEP 4: a grey version of the picture, then copy the coloured pixels on top through the stencil
    grey = cv2.cvtColor(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    out = grey.copy()
    out[mask > 0] = frame[mask > 0]

    share = 100 * np.count_nonzero(mask) / mask.size
    ev.write(out, f"{colour}: {share:.1f} % of the picture", 20, 40, 0.8)
    ev.show(out, "colour pop")
    ev.show(mask, "the mask (stencil)")

print(f"last colour: {colour}, {share:.1f} % of the picture")
ev.save(out, "colour_pop")
ev.save(mask, "colour_pop_mask")
