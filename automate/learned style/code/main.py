"""
Learned Style
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
import numpy as np
from sklearn.neighbors import KNeighborsRegressor

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)


# STEP 1: three numbers that describe a scene
def scene_numbers(picture):
    grey = cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY)
    colourful = cv2.cvtColor(picture, cv2.COLOR_BGR2HSV)[:, :, 1].mean()
    return [round(float(grey.mean()), 1), round(float(grey.std()), 1), round(float(colourful), 1)]


# STEP 2: the examples. Each label is "brightness|contrast|saturation": split it into three numbers
ev.start("Learn my style (L5)")
scenes, labels = ev.load_examples(ev.option("data", "my_style"))
settings = []
for label in labels:
    b, c, s = label.split("|")
    settings.append([float(b), float(c), float(s)])
model = KNeighborsRegressor(n_neighbors=5).fit(scenes, settings)
print("learned from", len(settings), "examples")

for frame in ev.frames(test="dark"):
    # STEP 3: predict the settings this user would choose for this scene
    b, c, s = model.predict([scene_numbers(frame)])[0]

    # STEP 4: apply them (contrast and brightness, then saturation), as in manual adjustment
    out = cv2.convertScaleAbs(frame, alpha=c, beta=b)
    hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * s, 0, 255).astype(np.uint8)
    out = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    if ev.button("save my choice"):
        my = [ev.slider("brightness", 0, -100, 100), ev.slider("contrast", 1.0, 0.5, 3.0), ev.slider("saturation", 1.0, 0.0, 2.0)]
        ev.save_example("my_style_new", f"{my[0]}|{my[1]}|{my[2]}", scene_numbers(frame))
    ev.show(np.hstack([frame, out]), "before | your style")

print(f"scene {scene_numbers(frame)} -> brightness {b:+.0f}, contrast {c:.2f}, saturation {s:.2f}")
ev.save(np.hstack([frame, out]), "my_style")
