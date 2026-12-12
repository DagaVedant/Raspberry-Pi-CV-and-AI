"""
Count the Candies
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

# STEP 1: start; hue ranges and the colour to draw each outline in (B, G, R)
ev.start("Candy counter")
COLOURS = {"red": ([(0, 10), (170, 179)], (0, 0, 255)), "yellow": ([(22, 35)], (0, 220, 255)),
           "green": ([(35, 85)], (0, 200, 0)), "blue": ([(95, 130)], (255, 120, 0))}

for frame in ev.frames(test="candies"):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    counts = {}
    for name in COLOURS:
        ranges, draw_colour = COLOURS[name]

        # STEP 2: the mask for this colour (only strong colours: saturation above 100)
        mask = np.zeros(frame.shape[:2], np.uint8)
        for low, high in ranges:
            mask = cv2.bitwise_or(mask, cv2.inRange(hsv, (low, 100, 60), (high, 255, 255)))

        # STEP 3: the outlines of the white blobs; ignore tiny specks (area under 300 pixels)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        candies = []
        for c in contours:
            if cv2.contourArea(c) > 300:
                candies.append(c)
        counts[name] = len(candies)
        cv2.drawContours(frame, candies, -1, draw_colour, 3)

    # STEP 4: write the counts
    text = ""
    for name in counts:
        text = text + f"{name} {counts[name]}  "
    ev.write(frame, text, 15, 30, 0.8)
    ev.show(frame, "candies")

print("counted:", text, "  total", sum(counts.values()))
ev.save(frame, "candy_counter")
