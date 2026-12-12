"""
Noise Measurement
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
ev.start("Noise meter")
previous = None
readings = []

for frame in ev.frames(test="dark"):
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32)
    if previous is not None:
        # STEP 2: the difference between this picture and the last one
        change = grey - previous
        # STEP 3: noise = how spread out those differences are (the "standard deviation")
        noise = float(np.std(change)) / 1.41          # divide by about 1.41: two noisy pictures were compared
        readings.append(noise)
        ev.write(frame, f"noise {noise:.1f}   light {grey.mean():.0f}", 20, 40, 0.8)
    previous = grey
    ev.show(frame, "noise")

# STEP 4: the average noise
average = sum(readings) / len(readings)
print(f"average noise: {average:.1f} (below 2 is clean, above 6 is grainy)")
print(f"average light: {grey.mean():.0f}")
ev.save(frame, "noise")
