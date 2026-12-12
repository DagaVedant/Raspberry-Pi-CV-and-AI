"""
Low Light Boost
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

# STEP 1: start; CLAHE works on tiles of an 8 x 8 grid
ev.start("Low-light boost (L3 smart)")
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
recent = []

for frame in ev.frames(test="dark"):
    # STEP 2: night mode first: the average of the last 8 pictures removes grain
    recent.append(frame.astype(np.float32))
    if len(recent) > 8:
        recent.pop(0)
    calm = (sum(recent) / len(recent)).astype(np.uint8)

    # STEP 3: work on brightness only (V in HSV), so the colours stay the same
    hue, sat, value = cv2.split(cv2.cvtColor(calm, cv2.COLOR_BGR2HSV))
    value = cv2.convertScaleAbs(value, alpha=2.5)        # brighter...
    value = clahe.apply(value)                           # ...then the smart part: contrast tile by tile

    # STEP 4: back to B, G, R
    smart = cv2.cvtColor(cv2.merge([hue, sat, value]), cv2.COLOR_HSV2BGR)
    simple = cv2.convertScaleAbs(frame, alpha=3.0)       # the plain way, for comparison
    ev.show(np.hstack([simple, smart]), "simple x3 | smart (night mode + CLAHE)")

# STEP 5: compare grain and brightness
grain_simple = np.std(cv2.Laplacian(cv2.cvtColor(simple, cv2.COLOR_BGR2GRAY), cv2.CV_64F))
grain_smart = np.std(cv2.Laplacian(cv2.cvtColor(smart, cv2.COLOR_BGR2GRAY), cv2.CV_64F))
print(f"brightness: simple {simple.mean():.0f}, smart {smart.mean():.0f}")
print(f"grain:      simple {grain_simple:.1f}, smart {grain_smart:.1f}")
ev.save(np.hstack([frame, simple, smart]), "low_light")
