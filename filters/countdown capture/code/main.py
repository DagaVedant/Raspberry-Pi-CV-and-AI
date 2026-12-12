"""
Countdown Capture
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import numpy as np

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the booth is "waiting"
ev.start("Countdown")
counting = False
started_at = 0
saved = []

for frame in ev.frames(test="booth"):
    clean = frame.copy()                       # keep a copy without any writing on it

    # STEP 2: the button starts the countdown
    if ev.button("take photo") and not counting:
        counting = True
        started_at = ev.now()

    # STEP 3: while counting: how many seconds are left?
    if counting:
        left = 3 - (ev.now() - started_at)
        if left > 0:
            ev.write(frame, str(int(left) + 1), 280, 280, 5.0, (40, 200, 255))
        else:
            # STEP 4: time is up: save the clean photo, flash white, go back to waiting
            path = ev.save_photo(clean, "countdown")
            saved.append(path)
            print("saved", path)
            frame = np.full(frame.shape, 255, np.uint8)
            counting = False
    ev.show(frame, "booth")

print("photos taken:", len(saved))
if len(saved) > 0:
    ev.save(clean, "countdown_photo")
