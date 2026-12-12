"""
Ghost Trails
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

# STEP 1: start; "memory" is a running average of all the pictures so far
ev.start("Ghost trails")
memory = None

for frame in ev.frames(test="pose_jumps"):
    picture = frame.astype(np.float32)
    if memory is None:
        memory = picture.copy()

    # STEP 2: how long the trail lasts: a small "fade" = a long memory
    fade = ev.slider("fade", 0.15, 0.02, 0.6)
    style = ev.choice("style", ["ghost", "light painting"])

    # STEP 3: update the memory
    if style == "ghost":
        cv2.accumulateWeighted(picture, memory, fade)      # memory = (1 - fade) x memory + fade x picture
    else:
        memory = np.maximum(memory * (1 - fade / 4), picture)   # keep the brightest value: light painting

    # STEP 4: show the memory
    out = np.clip(memory, 0, 255).astype(np.uint8)
    ev.show(out, "ghost trails")

print(f"style {style}, fade {fade}: a trail lasts about {1 / fade:.0f} pictures")
ev.save(out, "ghost_trails")
