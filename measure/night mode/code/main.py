"""
Night Mode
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


def noise_of(picture):
    """Grain estimate: how much each pixel differs from a smoothed copy of the picture."""
    grey = cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY).astype(np.float32)
    return float(np.std(grey - cv2.GaussianBlur(grey, (5, 5), 0)))


# STEP 1: start; a list holds the most recent pictures
ev.start("Night mode")
recent = []
for frame in ev.frames(test="dark"):
    # STEP 2: keep only the last 10 pictures (as decimal numbers, so the sum does not overflow)
    recent.append(frame.astype(np.float32))
    if len(recent) > 10:
        recent.pop(0)

    # STEP 3: the average of the stack, then brighten it 3 times
    stacked = sum(recent) / len(recent)
    night = np.clip(stacked * 3, 0, 255).astype(np.uint8)
    plain = np.clip(frame.astype(np.float32) * 3, 0, 255).astype(np.uint8)

    # STEP 4: show the plain brightened picture and the night-mode one side by side
    ev.show(np.hstack([plain, night]), "plain x3  |  night mode x3")

# STEP 5: measure the grain in both
print(f"grain, plain brightening: {noise_of(plain):.1f}")
print(f"grain, night mode:        {noise_of(night):.1f}")
ev.save(np.hstack([plain, night]), "night_mode")
