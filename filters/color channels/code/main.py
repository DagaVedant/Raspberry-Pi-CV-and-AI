"""
Color Channels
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
ev.start("Colour channels")

for frame in ev.frames(test="booth"):
    # STEP 2: split the picture into its three channels (each one is a grey picture)
    blue, green, red = cv2.split(frame)

    # STEP 3: the filter you choose: put the channels back in a different order
    look = ev.choice("filter", ["normal", "swap red/blue", "alien", "red only"])
    if look == "swap red/blue":
        out = cv2.merge([red, green, blue])
    elif look == "alien":
        out = cv2.merge([green, red, blue])
    elif look == "red only":
        zero = np.zeros_like(red)
        out = cv2.merge([zero, zero, red])
    else:
        out = frame

    # STEP 4: show the three channels small, next to the result
    channels = np.vstack([blue, green, red])
    channels = cv2.cvtColor(cv2.resize(channels, (160, 360)), cv2.COLOR_GRAY2BGR)
    ev.show(out, "result")
    ev.show(channels, "B / G / R channels")

print("average blue, green, red:", round(blue.mean()), round(green.mean()), round(red.mean()))
ev.save(out, "channels_" + look.replace(" ", "_").replace("/", "_"))
