"""
The Booth Brain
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

# STEP 1: start in IDLE
ev.start("Booth brain")
state = "IDLE"
since = 0.0
previous = None
photo = None

for frame in ev.frames(test="hands"):
    # STEP 2: the inputs: how much moved, and the gesture
    grey = cv2.GaussianBlur(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (21, 21), 0)
    moved = 0
    if previous is not None:
        moved = np.mean(cv2.absdiff(grey, previous) > 25) * 100
    previous = grey
    gesture, sure = ev.gesture(frame)
    old_state = state

    # STEP 3: the rules: one block per state
    if state == "IDLE" and moved > 1:
        state = "READY"
    elif state == "READY" and gesture == "thumbs_up":
        state = "COUNTDOWN"
    elif state == "COUNTDOWN" and ev.now() - since >= 3:
        photo = frame.copy()
        ev.save_photo(photo, "brain")
        state = "SHARE"
    elif state == "SHARE" and ev.now() - since >= 4:
        state = "IDLE"

    # STEP 4: a new state? Remember when it started, and print it
    if state != old_state:
        since = ev.now()
        print(f"{ev.now():5.1f} s  {old_state} -> {state}")
    if state == "COUNTDOWN":
        ev.write(frame, str(3 - int(ev.now() - since)), 280, 280, 5.0)
    if state == "SHARE":
        frame = photo
    ev.write(frame, state, 20, 40, 1.0, (0, 220, 255))
    ev.show(frame, "booth brain")
print("final state:", state)
