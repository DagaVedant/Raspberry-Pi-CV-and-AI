"""
Slow Motion and Time-Lapse
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; two lists
ev.start("Slow motion and time-lapse")
kept_all = []
kept_some = []
count = 0

# STEP 2: collect pictures
for frame in ev.frames(test="ball"):
    count = count + 1
    small = cv2.resize(frame, (320, 240))
    kept_all.append(small)
    if count % 10 == 0:                     # % = remainder: true for pictures 10, 20, 30...
        kept_some.append(small)
    ev.show(frame, "camera")


# STEP 3: a function that writes a list of pictures as a video at a chosen speed
def write_video(path, pictures, fps):
    writer = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"mp4v"), fps, (320, 240))
    for p in pictures:
        writer.write(p)
    writer.release()
    print(f"{path}: {len(pictures)} pictures at {fps} fps = {len(pictures) / fps:.1f} seconds")


# STEP 4: the camera ran at about 15 pictures per second
print(f"recorded {count} pictures = {count / 15:.1f} seconds of real time")
write_video("data/timelapse.mp4", kept_some, 15)
write_video("data/slow_motion.mp4", kept_all, 4)
