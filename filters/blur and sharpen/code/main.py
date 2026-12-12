"""
Blur and Sharpen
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

# STEP 1: start; the sharpen kernel: 5 x the pixel, minus its 4 neighbours (the numbers add up to 1)
ev.start("Blur and sharpen")
SHARPEN = np.array([[0, -1, 0],
                    [-1, 5, -1],
                    [0, -1, 0]], np.float32)

for frame in ev.frames(test="booth"):
    # STEP 2: the blur size must be an odd number (the window needs a middle pixel)
    size = ev.slider("blur size", 15, 1, 51)
    if size % 2 == 0:
        size = size + 1
    soft = cv2.GaussianBlur(frame, (size, size), 0)

    # STEP 3: sharpen with our own kernel
    crisp = cv2.filter2D(frame, -1, SHARPEN)

    # STEP 4: show all three
    ev.show(np.hstack([soft, frame, crisp]), "blurred | original | sharpened")


def edge_strength(picture):
    return cv2.Laplacian(cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY), cv2.CV_64F).var()


# STEP 5: measure: the sharpness score from the focus score for each
print(f"sharpness  blurred {edge_strength(soft):.0f}   original {edge_strength(frame):.0f}   sharpened {edge_strength(crisp):.0f}")
ev.save(np.hstack([soft, frame, crisp]), "blur_sharpen")
