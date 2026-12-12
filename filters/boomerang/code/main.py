"""
Boomerang
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import os

import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start
ev.start("Boomerang")
recording = []
clips = 0

for frame in ev.frames(test="booth"):
    # STEP 2: the button starts a recording
    if ev.button("record boomerang") and len(recording) == 0:
        recording.append(frame.copy())
        print("recording...")
    elif 0 < len(recording) < 30:                       # 30 pictures = 2 seconds at 15 fps
        recording.append(frame.copy())
        ev.write(frame, "REC", 20, 40, 1.2, (0, 0, 255))

    # STEP 3: when 30 pictures are in the list: forwards + backwards
    if len(recording) == 30:
        backwards = recording[::-1]                    # [::-1] = the same list, back to front
        clip = recording + backwards + recording + backwards
        clips = clips + 1
        path = os.path.join("data", f"boomerang_{clips}.mp4")
        writer = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"mp4v"), 15, (frame.shape[1], frame.shape[0]))
        for picture in clip:
            writer.write(picture)
        writer.release()
        print(f"saved {path}: {len(clip)} pictures = {len(clip) / 15:.1f} seconds")
        recording = []
    ev.show(frame, "boomerang")

print("boomerang clips saved:", clips)
