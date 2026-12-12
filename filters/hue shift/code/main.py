"""
Hue Shift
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
ev.start("Hue shift")

for frame in ev.frames(test="booth"):
    # STEP 2: from B, G, R to H, S, V. In OpenCV hue runs 0..179 (half of 0..360 degrees)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    hue, sat, val = cv2.split(hsv)

    # STEP 3: two sliders
    shift = ev.slider("hue shift", 60, 0, 179)
    strength = ev.slider("saturation x", 1.0, 0.0, 2.0)

    # STEP 4: move the hue around the wheel (% 180 wraps 185 back to 5) and scale the saturation
    hue = ((hue.astype(np.int32) + shift) % 180).astype(np.uint8)
    sat = np.clip(sat * strength, 0, 255).astype(np.uint8)

    # STEP 5: back to B, G, R to show it
    out = cv2.cvtColor(cv2.merge([hue, sat, val]), cv2.COLOR_HSV2BGR)
    ev.show(np.hstack([frame, out]), "before | after")

print(f"hue shift {shift} (= {shift * 2} degrees), saturation x{strength}")
ev.save(np.hstack([frame, out]), "hue_shift")
