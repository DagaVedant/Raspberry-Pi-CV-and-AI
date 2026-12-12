"""
Air Digit Recognition
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: the digits: each picture is 64 numbers from 0 (white paper) to 16 (black ink)
ev.start("Air digits")
digits = load_digits()
train_x, test_x, train_y, test_y = train_test_split(digits.data, digits.target, test_size=0.25, random_state=0)
net = MLPClassifier(hidden_layer_sizes=(64,), max_iter=800, random_state=0).fit(train_x, train_y)
print(f"trained on {len(train_y)} digits; {net.score(test_x, test_y) * 100:.1f} % right on {len(test_y)} new ones")

# STEP 2: your drawing: white lines on black. Cut it tight around the ink, with a margin
drawing = cv2.imread("data/air_drawing.png", cv2.IMREAD_GRAYSCALE)
if drawing is None or drawing.max() == 0:
    print("no air drawing yet: run the air drawing project first")
    raise SystemExit
ys, xs = np.nonzero(drawing)
x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
side = int(max(x1 - x0, y1 - y0) * 1.25)                       # a square, a little bigger than the ink
cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
square = np.zeros((side, side), np.uint8)
part = drawing[max(cy - side // 2, 0):cy + side // 2, max(cx - side // 2, 0):cx + side // 2]
square[:part.shape[0], :part.shape[1]] = part

# STEP 3: shrink to 8 x 8 and scale to 0..16, like the training digits
small = cv2.resize(square, (8, 8), interpolation=cv2.INTER_AREA)
numbers = (small / 255 * 16).reshape(1, 64)

# STEP 4: ask the network, and show how sure it is about each digit
chances = net.predict_proba(numbers)[0]
print(f"you drew a {int(np.argmax(chances))} ({chances.max() * 100:.0f} % sure)")
print("second guess:", int(np.argsort(chances)[-2]))
ev.save(cv2.resize(small, (160, 160), interpolation=cv2.INTER_NEAREST), "what_the_network_sees")
