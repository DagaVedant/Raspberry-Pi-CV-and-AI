"""
Prop Detector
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

# STEP 1: start; load YOLO (about 6 MB); the props the booth reacts to
ev.start("Prop detector")
model = YOLO("models/yolo11n.pt")
PROPS = ["cup", "cell phone", "sports ball", "book", "teddy bear", "bottle", "umbrella", "backpack"]
totals = {}

for frame in ev.frames(test="people"):
    # STEP 2: detect. conf = only answers it is at least 40 % sure about
    result = model(frame, conf=0.4, verbose=False)[0]

    # STEP 3: each box: its class name, how sure, and its corners
    for box in result.boxes:
        name = result.names[int(box.cls)]
        sure = float(box.conf)
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        totals[name] = totals.get(name, 0) + 1

        # STEP 4: draw it; props get a star
        colour = (200, 200, 200)                     # grey for ordinary objects...
        if name in PROPS:
            colour = (0, 200, 255)                   # ...orange for props
        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), colour, 2)
        ev.write(frame, f"{name} {sure:.2f}", x1, y1 - 6, 0.6)
        if name in PROPS:
            cv2.drawMarker(frame, (int((x1 + x2) / 2), int(y1) + 24), colour, cv2.MARKER_STAR, 36, 3)
    ev.show(frame, "props")

# STEP 5: how often each kind of object was seen
print("objects seen (summed over all pictures):")
for name in totals:
    print(f"  {name:12} {totals[name]}")
ev.save(frame, "prop_detector")
