"""
Model Quantization
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import glob
import time

import cv2
import numpy as np
import onnxruntime
from onnxruntime.quantization import QuantType, quantize_dynamic
from ultralytics import YOLO

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: export the "what is it?" classifier (object recognition) to ONNX, then quantize a copy to 8-bit
ev.start("Quantization")
os.makedirs("models", exist_ok=True)
path = YOLO("models/yolo11n-cls.pt").export(format="onnx", imgsz=224, verbose=False)
quantize_dynamic(path, "models/yolo11n-cls-int8.onnx", weight_type=QuantType.QInt8, per_channel=True)
for name in [path, "models/yolo11n-cls-int8.onnx"]:
    print(f"{os.path.basename(name):24} {os.path.getsize(name) / 1e6:5.1f} MB")


# STEP 2: a picture -> the 1 x 3 x 224 x 224 numbers the model expects (RGB, 0..1)
def prepare(picture):
    rgb = cv2.cvtColor(cv2.resize(picture, (224, 224)), cv2.COLOR_BGR2RGB)
    return (rgb.astype(np.float32) / 255).transpose(2, 0, 1)[None]


# STEP 3: both models look at the same real photos; keep their 1000 scores and time them
photos = []
for f in sorted(glob.glob("photos/*.jpg")):
    photos.append(cv2.imread(f))
if not photos:
    raise SystemExit("put some .jpg photos in ai/model quantization/photos first")
answers = {}
for name in [path, "models/yolo11n-cls-int8.onnx"]:
    session = onnxruntime.InferenceSession(name)
    t0 = time.time()
    answers[name] = []
    for p in photos:
        answers[name].append(session.run(None, {session.get_inputs()[0].name: prepare(p)})[0][0])
    print(f"{os.path.basename(name):24} {(time.time() - t0) / len(photos) * 1000:5.1f} ms per photo")

# STEP 4: do they agree? The same best guess, or at least the original's guess among the small model's top 5?
same, top5 = 0, 0
for k in range(len(photos)):
    best = int(np.argmax(answers[path][k]))
    small_top5 = np.argsort(answers["models/yolo11n-cls-int8.onnx"][k])[-5:]
    same = same + (best == small_top5[-1])
    top5 = top5 + (best in small_top5)
print(f"same best guess for {same} of {len(photos)} photos; the original's answer in the top 5 for {top5}")
