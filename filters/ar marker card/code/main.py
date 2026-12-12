"""
AR Marker Card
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

# STEP 1: start; the marker family (4 x 4 squares, 50 different markers) and a detector
ev.start("AR marker hat")
family = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
detector = cv2.aruco.ArucoDetector(family)
if ev.option("print-marker", "no") != "no":
    cv2.imwrite("data/marker_7.png", cv2.aruco.generateImageMarker(family, 7, 600))
seen = 0

for frame in ev.frames(test="marker"):
    # STEP 2: find markers: their corners and their ID numbers
    corners, ids, _ = detector.detectMarkers(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
    if ids is not None:
        for k in range(len(ids)):
            seen = seen + 1
            # STEP 3: the 4 corners -> the marker's centre and width
            pts = corners[k][0]
            centre_x = pts[:, 0].mean()
            top_y = pts[:, 1].min()
            width = np.linalg.norm(pts[0] - pts[1])
            # STEP 4: the hat: centred on the marker, just above its top edge, as wide as the marker
            ev.sticker(frame, "party_hat", centre_x, top_y - width * 0.6, width * 1.1)
            cv2.polylines(frame, [pts.astype(np.int32)], True, (0, 255, 0), 2)
            ev.write(frame, f"marker {ids[k][0]}", centre_x - 50, top_y + width + 30, 0.7)
    ev.show(frame, "AR hat")

print(f"marker seen in {seen} pictures; last width {width:.0f} pixels")
ev.save(frame, "ar_hat")
