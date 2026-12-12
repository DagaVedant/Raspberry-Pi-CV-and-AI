"""
Confidence and Mistakes
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
from ultralytics import YOLO

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; one photo, and four harder versions of it
ev.start("Confidence and mistakes")
model = YOLO("models/yolo11n-cls.pt")
photo = ev.picture(test="street_people")
versions = {
    "original": photo,
    "dark": cv2.convertScaleAbs(photo, alpha=0.25),
    "blurred": cv2.GaussianBlur(photo, (31, 31), 0),
    "upside down": cv2.rotate(photo, cv2.ROTATE_180),
    "tiny (32 px)": cv2.resize(cv2.resize(photo, (32, 24)), (photo.shape[1], photo.shape[0])),
}

# STEP 2: ask the model about each version, and keep its best guess
print(f"{'version':14} best guess            sure")
row = []
for name in versions:
    result = model(versions[name], verbose=False)[0]
    best = result.probs.top1
    sure = float(result.probs.top1conf)
    print(f"{name:14} {result.names[best]:20} {sure * 100:5.1f} %")

    # STEP 3: a small labelled copy of each version for the picture
    small = cv2.resize(versions[name], (240, 180))
    ev.write(small, name, 8, 22, 0.6)
    ev.write(small, f"{result.names[best][:14]} {sure * 100:.0f}%", 8, 170, 0.6)
    row.append(small)

# STEP 4: all five in two rows; a black tile fills the last space
row.append(row[0] * 0)
sheet = cv2.vconcat([cv2.hconcat(row[:3]), cv2.hconcat(row[3:])])
ev.save(sheet, "confidence")
ev.show(sheet, "confidence")
