"""
Auto Fix
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import math

import cv2
import numpy as np

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)


# STEP 1: the three rules as functions
def auto_levels(picture):
    low, high = np.percentile(picture, 1), np.percentile(picture, 99)
    return np.clip((picture - low) * 255.0 / (high - low), 0, 255).astype(np.uint8)


def auto_gamma(picture):
    mean = picture.mean() / 255
    gamma = math.log(0.5) / math.log(mean)          # the gamma that turns the mean into 0.5
    table = np.zeros(256, np.uint8)
    for v in range(256):
        table[v] = round(255 * (v / 255) ** gamma)
    return cv2.LUT(picture, table), gamma


def grey_world(picture):
    means = picture.reshape(-1, 3).mean(axis=0)     # average Blue, Green, Red
    return np.clip(picture * (means.mean() / means), 0, 255).astype(np.uint8)


ev.start("Auto-fix (L2 automatic)")

# STEP 2: live: one button switches the auto-fix on and off
for frame in ev.frames(test="dark"):
    if ev.choice("auto-fix", ["on", "off"]) == "on":
        frame = grey_world(auto_gamma(auto_levels(frame))[0])
    ev.show(frame, "booth")
