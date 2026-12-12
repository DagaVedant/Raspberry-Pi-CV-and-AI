"""
Your Photo on a Billboard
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

# STEP 1: start; a plain dark wall and the billboard's 4 corners on it (TL, TR, BR, BL)
ev.start("Billboard")
street = np.full((360, 640, 3), 60, np.uint8)
board = np.float32([[380, 90], [600, 130], [600, 300], [380, 290]])

for frame in ev.frames(test="booth"):
    # STEP 2: the corners of the camera picture
    h, w = frame.shape[0], frame.shape[1]
    photo_corners = np.float32([[0, 0], [w, 0], [w, h], [0, h]])

    # STEP 3: the warp that moves the photo's corners onto the billboard's corners
    warp = cv2.getPerspectiveTransform(photo_corners, board)
    bent = cv2.warpPerspective(frame, warp, (street.shape[1], street.shape[0]))

    # STEP 4: a mask of the billboard area, then paste the bent photo there
    mask = np.zeros(street.shape[:2], np.uint8)
    cv2.fillConvexPoly(mask, board.astype(np.int32), 255)
    out = street.copy()
    out[mask > 0] = bent[mask > 0]
    ev.show(out, "billboard")

print("billboard area:", np.count_nonzero(mask), "pixels")
print("warp matrix (3 x 3):")
print(np.round(warp, 3))
ev.save(out, "billboard")
