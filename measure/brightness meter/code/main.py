"""
Brightness Meter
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

# STEP 1: start; we will remember the worst moments
ev.start("Light meter")
darkest_mean = 255
most_burnt = 0

for frame in ev.frames(test="lights"):
    # STEP 2: one grey number per pixel, then three measurements
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    mean = grey.mean()                                   # average brightness 0..255
    black = np.mean(grey < 10) * 100                     # % of pixels that are almost black
    white = np.mean(grey > 245) * 100                    # % of pixels that are almost white

    # STEP 3: remember the extremes
    darkest_mean = min(darkest_mean, mean)
    most_burnt = max(most_burnt, white)

    # STEP 4: show the numbers and a bar as long as the brightness
    cv2.rectangle(frame, (20, 60), (20 + int(mean * 2), 80), (40, 200, 240), -1)
    ev.write(frame, f"light {mean:.0f}  black {black:.0f}%  white {white:.0f}%", 20, 40, 0.8)
    ev.show(frame, "light meter")

# STEP 5: the report
print(f"darkest average: {darkest_mean:.0f}")
print(f"most burnt-out: {most_burnt:.0f} % of the picture")
ev.save(frame, "light_meter")
