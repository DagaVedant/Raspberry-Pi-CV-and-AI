"""
Face-Aware Exposure
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import math

import cv2
import numpy as np

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the face brightness we want (a little brighter than middle grey)
ev.start("Face-aware exposure")
TARGET = 150
fixed = 0
before = after = 0.0
gamma = 1.0

for frame in ev.frames(test="dark"):
    out = frame
    faces = ev.find_faces(frame)
    if len(faces) > 0:
        # STEP 2: measure the face only: the grey brightness inside its box
        f = faces[0]
        x, y, w, h = int(f["x"]), int(f["y"]), int(f["w"]), int(f["h"])
        face_grey = cv2.cvtColor(frame[max(y, 0):y + h, max(x, 0):x + w], cv2.COLOR_BGR2GRAY)
        before = face_grey.mean()

        # STEP 3: the gamma that moves the face's brightness to the target
        gamma = math.log(TARGET / 255) / math.log(max(before, 1) / 255)
        table = np.zeros(256, np.uint8)
        for v in range(256):
            table[v] = round(255 * (v / 255) ** gamma)
        out = cv2.LUT(frame, table)

        # STEP 4: check: the face's brightness after the fix
        after = cv2.cvtColor(out[max(y, 0):y + h, max(x, 0):x + w], cv2.COLOR_BGR2GRAY).mean()
        fixed = fixed + 1
        cv2.rectangle(out, (x, y), (x + w, y + h), (0, 255, 0), 2)
    ev.show(np.hstack([frame, out]), "before | face-aware")

print(f"face brightness: before {before:.0f}, after {after:.0f} (target {TARGET}); gamma {gamma:.2f}")
print("pictures fixed:", fixed)
ev.save(np.hstack([frame, out]), "face_exposure")
