"""
Frame Rate
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import time

import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start
ev.start("Frames per second")
timings = {}

for frame in ev.frames(test="booth"):
    t0 = time.time()

    # STEP 2: choose a picture size, and how much work to do on each picture
    size = ev.choice("size", ["320 x 240", "640 x 480", "1280 x 960"])
    work = ev.choice("work", ["none", "blur", "heavy blur"])
    w = int(size.split(" x ")[0])
    picture = cv2.resize(frame, (w, w * 3 // 4))

    # STEP 3: the work
    if work == "blur":
        picture = cv2.GaussianBlur(picture, (15, 15), 0)
    elif work == "heavy blur":
        picture = cv2.GaussianBlur(picture, (61, 61), 0)

    # STEP 4: how long did this picture take? 1 / time = pictures per second
    seconds = time.time() - t0
    key = size + ", " + work
    timings[key] = seconds * 1000
    ev.write(picture, f"{key}: {seconds * 1000:.1f} ms", 10, 30, 0.6)
    ev.show(picture, "fps")

# STEP 5: the table: time per picture and the fps that allows
for key in timings:
    print(f"{key:24}: {timings[key]:6.1f} ms per picture -> up to {1000 / max(timings[key], 0.1):6.0f} fps")
