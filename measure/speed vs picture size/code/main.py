"""
Speed Against Picture Size
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import time

from ultralytics import YOLO

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the model and a street photo with a bus and several people
ev.start("Speed vs size")
model = YOLO("models/yolo11n.pt")
photo = ev.picture(test="street_people")
print("size   ms per picture   pictures per second   people found")

# STEP 2: try four sizes
for size in [160, 320, 480, 640]:
    # STEP 3: one untimed run to warm up (a new size needs extra setup), then time 10 runs and keep the
    # fastest (other programs on the Pi can slow down a single run)
    model(photo, imgsz=size, verbose=False)
    fastest = 1000.0
    for _ in range(10):
        t0 = time.time()
        result = model(photo, imgsz=size, verbose=False)[0]
        fastest = min(fastest, time.time() - t0)
    ms = fastest * 1000

    # STEP 4: how many people did it find at this size?
    people = 0
    for box in result.boxes:
        if result.names[int(box.cls)] == "person":
            people = people + 1
    print(f"{size:4}   {ms:10.0f}       {1000 / ms:12.1f}          {people}")
print("pick the smallest size that still finds what your booth needs")
