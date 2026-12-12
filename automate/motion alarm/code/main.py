"""
Motion Alarm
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
ev.start("Motion alarm")
previous = None
wake_ups = 0
awake = False

for frame in ev.frames(test="crossing"):
    # STEP 2: grey and a little blurred, so tiny flickers do not count
    grey = cv2.GaussianBlur(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (21, 21), 0)
    if previous is None:
        previous = grey
        continue

    # STEP 3: the difference picture; changed by more than 25 = "moved"
    diff = cv2.absdiff(grey, previous)
    moved = diff > 25
    share = 100 * np.count_nonzero(moved) / moved.size
    previous = grey

    # STEP 4: more than 1 % of the picture moved -> wake up
    limit = ev.slider("alarm at (%)", 1.0, 0.1, 10.0)
    if share > limit and not awake:
        wake_ups = wake_ups + 1
        print(f"motion! {share:.1f} % moved -> booth wakes up (time {ev.now():.1f} s)")
    awake = share > limit

    frame[moved] = (0, 0, 255)                     # paint the moving pixels red
    ev.write(frame, f"moved: {share:.1f} %", 20, 40, 0.9)
    ev.show(frame, "motion")

print("wake-ups:", wake_ups)
ev.save(frame, "motion_alarm")
