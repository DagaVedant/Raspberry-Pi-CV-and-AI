"""
Focus Measurement
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)


# STEP 1: a function that turns a picture into ONE sharpness number
def sharpness(picture):
    grey = cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY)
    edges = cv2.Laplacian(grey, cv2.CV_64F)       # large numbers where brightness changes suddenly
    return edges.var()                            # var = how spread out they are


ev.start("Focus score")

# STEP 2: live: score every picture and warn below a limit you choose with a slider
for frame in ev.frames(test="booth"):
    limit = ev.slider("blur limit", 100, 10, 500)
    score = sharpness(frame)
    if score < limit:
        ev.write(frame, f"TOO BLURRY ({score:.0f})", 20, 40, 1.0, (60, 60, 255))
    else:
        ev.write(frame, f"sharp ({score:.0f})", 20, 40, 1.0, (60, 220, 60))
    ev.show(frame, "focus")

# STEP 3: the last result
print(f"last live score: {score:.0f}, limit {limit}")
ev.save(frame, "focus")
