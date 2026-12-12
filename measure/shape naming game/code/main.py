"""
Shape Naming Game
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import math

import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; names for each number of corners
ev.start("Shape game")
NAMES = {3: "triangle", 5: "pentagon", 6: "hexagon"}

for frame in ev.frames(test="shapes"):
    # STEP 2: dark shapes on light paper: a threshold makes the mask (Otsu picks the level by itself)
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(grey, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    found = []

    for c in contours:
        area = cv2.contourArea(c)
        if area < 1000:
            continue
        # STEP 3: simplify the outline: allow it to move up to 2 % of the perimeter
        perimeter = cv2.arcLength(c, True)
        corners = len(cv2.approxPolyDP(c, 0.02 * perimeter, True))
        roundness = 4 * math.pi * area / (perimeter * perimeter)

        # STEP 4: name it
        if roundness > 0.85 and corners > 6:
            name = "circle"
        elif corners == 4:
            x, y, w, h = cv2.boundingRect(c)
            if 0.9 < w / h < 1.1:                          # as wide as it is tall
                name = "square"
            else:
                name = "rectangle"
        else:
            name = NAMES.get(corners, f"{corners} corners")
        found.append(name)
        x, y, w, h = cv2.boundingRect(c)
        ev.write(frame, name, x, y - 8, 0.7, (40, 40, 40))
    ev.show(frame, "shapes")

print(f"found {len(found)} shapes:", ", ".join(sorted(found)))
ev.save(frame, "shape_game")
