"""
Invisibility Cloak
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

# STEP 1: start; frames of the empty room go into a list
ev.start("Invisibility cloak")
empty = []
room = None
vanished = []

for frame in ev.frames(test="cloak", loop=False):
    # STEP 2: the first 30 pictures (2 seconds): learn the empty room
    if len(empty) < 30:
        empty.append(frame.copy())                     # a clean copy, before we write on it
        ev.write(frame, "learning the empty room: step away!", 20, 40, 0.8)
        ev.show(frame, "cloak")
        continue                                       # skip the rest of the loop this time
    if room is None:                                   # once: the median of the 30 pictures ignores a passer-by
        room = np.median(np.array(empty), axis=0).astype(np.uint8)

    # STEP 3: find the red cloak (red is at BOTH ends of the hue circle)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    red = cv2.bitwise_or(cv2.inRange(hsv, (0, 170, 40), (6, 255, 255)), cv2.inRange(hsv, (165, 170, 40), (179, 255, 255)))   # strong red only, so skin stays
    red = cv2.dilate(red, np.ones((7, 7), np.uint8))   # grow the mask a little to hide the edges

    # STEP 4: show the room where the cloak is
    out = frame.copy()
    # the camera changes its exposure when the cloth comes in, so match the room's brightness to now
    gain = np.median(frame[red == 0][::50] / (room[red == 0][::50] + 1.0), axis=0)
    out[red > 0] = np.clip(room[red > 0] * gain, 0, 255).astype(np.uint8)
    vanished.append(100 * np.count_nonzero(red) / red.size)
    ev.show(out, "cloak")

print(f"learned the room from {len(empty)} pictures")
print(f"cloak hidden in {len(vanished)} pictures; at most {max(vanished):.0f} % of the picture vanished")
ev.save(np.hstack([frame, out]), "invisibility_cloak")
