"""
What Is It
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
from ultralytics import YOLO

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start, and load the model (the first time it is downloaded: about 6 MB)
ev.start("What is it?")
model = YOLO("models/yolo11n-cls.pt")

for frame in ev.frames(test="people"):
    # STEP 2: ask the model. verbose=False keeps it quiet
    result = model(frame, verbose=False)[0]

    # STEP 3: its 5 best guesses, with how sure it is (probability: 0 = no idea, 1 = certain)
    guesses = []
    for number in result.probs.top5:
        name = result.names[number]
        sure = float(result.probs.data[number])
        guesses.append((name, sure))

    # STEP 4: write them on the picture
    for k in range(len(guesses)):
        name, sure = guesses[k]
        ev.write(frame, f"{name}  {sure * 100:.0f} %", 20, 40 + k * 34, 0.8)
    ev.show(frame, "what is it?")

# STEP 5: the last answer
print("the model's 5 best guesses:")
for name, sure in guesses:
    print(f"  {name:20} {sure * 100:5.1f} %")
ev.save(frame, "what_is_it")
