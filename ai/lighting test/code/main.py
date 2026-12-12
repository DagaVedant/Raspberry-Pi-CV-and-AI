"""
Lighting Test
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import numpy as np

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: one photo with a face
ev.start("Lighting check")
photo = ev.picture(test="selfie")
rng = np.random.default_rng(0)
print("light   grain   face found?   score")

# STEP 2: make it darker and grainier step by step
for light in [1.0, 0.6, 0.4, 0.25, 0.15, 0.1, 0.06]:
    for grain in [0, 12]:
        test = photo.astype(np.float32) * light + rng.normal(0, grain, photo.shape)
        test = np.clip(test, 0, 255).astype(np.uint8)

        # STEP 3: ask the face finder
        faces = ev.find_faces(test)
        if len(faces) > 0:
            found, score = "yes", faces[0]["score"]
        else:
            found, score = "NO", 0

        # STEP 4: one row of the table
        print(f"{light * 100:4.0f} %  {grain:5}   {found:11}  {score:.2f}")
        if light == 0.1 and grain == 12:
            ev.save(test, "dark_and_grainy")
