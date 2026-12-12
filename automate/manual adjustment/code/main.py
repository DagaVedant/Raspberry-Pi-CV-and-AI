"""
Manual Adjustment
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
ev.start("Adjust (L1 manual)")

for frame in ev.frames(test="dark"):
    # STEP 2: the four sliders
    brightness = ev.slider("brightness", 0, -100, 100)
    contrast = ev.slider("contrast", 1.0, 0.5, 3.0)
    gamma = ev.slider("gamma", 1.0, 0.3, 2.5)
    saturation = ev.slider("saturation", 1.0, 0.0, 2.0)

    # STEP 3: contrast and brightness: new = old x contrast + brightness (kept between 0 and 255)
    out = cv2.convertScaleAbs(frame, alpha=contrast, beta=brightness)

    # STEP 4: gamma with a look-up table: 256 answers worked out once, then used for every pixel
    table = np.zeros(256, np.uint8)
    for value in range(256):
        table[value] = round(255 * (value / 255) ** gamma)
    out = cv2.LUT(out, table)

    # STEP 5: saturation lives in HSV
    hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * saturation, 0, 255).astype(np.uint8)
    out = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    ev.show(np.hstack([frame, out]), "before | after")

print(f"brightness {brightness}, contrast {contrast}, gamma {gamma}, saturation {saturation}")
print(f"average light: before {frame.mean():.0f}, after {out.mean():.0f}")
ev.save(np.hstack([frame, out]), "adjust_L1")
