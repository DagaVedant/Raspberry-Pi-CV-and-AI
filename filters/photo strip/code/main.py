"""
Photo Strip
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

# STEP 1: start; a list collects the 4 squares
ev.start("Photo strip")
squares = []

for frame in ev.frames(test="booth"):
    # STEP 2: mirror, then crop a square: all rows, and the columns in the middle
    frame = cv2.flip(frame, 1)
    h, w = frame.shape[0], frame.shape[1]
    left = (w - h) // 2
    square = frame[0:h, left:left + h]

    # STEP 3: every button press adds one square (made smaller: 300 x 300)
    if ev.button("snap") and len(squares) < 4:
        squares.append(cv2.resize(square, (300, 300)))
        print("photo", len(squares), "of 4")
    ev.write(square, f"{len(squares)} / 4", 20, 50, 1.2)
    ev.show(square, "camera")

    # STEP 4: four photos: add a white border to each and stack them on top of each other
    if len(squares) == 4:
        framed = []
        for s in squares:
            framed.append(cv2.copyMakeBorder(s, 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=(255, 255, 255)))
        strip = np.vstack(framed)
        print("strip size:", strip.shape[1], "x", strip.shape[0])
        ev.save_photo(strip, "strip")
        ev.save(strip, "photo_strip")
        squares = []
