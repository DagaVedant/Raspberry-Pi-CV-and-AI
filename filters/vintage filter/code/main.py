"""
Vintage Filter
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

# STEP 1: start; the sepia matrix: each row says how to make the new Blue, Green, Red from the old B, G, R
ev.start("Vintage")
SEPIA = np.array([[0.131, 0.534, 0.272],
                  [0.168, 0.686, 0.349],
                  [0.189, 0.769, 0.393]])

for frame in ev.frames(test="booth"):
    h, w = frame.shape[0], frame.shape[1]
    strength = ev.slider("vignette", 0.6, 0.0, 1.0)

    # STEP 2: sepia colours
    old = cv2.transform(frame, SEPIA)

    # STEP 3: the vignette mask: 1.0 in the middle, falling to (1 - strength) in the corners
    mask_x = cv2.getGaussianKernel(w, w / 2)
    mask_y = cv2.getGaussianKernel(h, h / 2)
    mask = mask_y @ mask_x.T                      # @ multiplies the two: a 2-D bump
    mask = 1 - strength + strength * mask / mask.max()
    old = (old * mask[:, :, None]).astype(np.float32)

    # STEP 4: film grain, then back to whole numbers 0..255
    old = old + np.random.normal(0, 8, old.shape)
    old = np.clip(old, 0, 255).astype(np.uint8)
    ev.show(np.hstack([frame, old]), "before | vintage")

print(f"vignette strength {strength}: corners at {100 * (1 - strength):.0f} % brightness")
ev.save(np.hstack([frame, old]), "vintage")
