"""
ONNX Export
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import time

import numpy as np
import onnxruntime
from skl2onnx import to_onnx
from sklearn.neural_network import MLPClassifier

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: train the pose network from the neural network project
ev.start("Export to ONNX")
numbers, labels = ev.load_examples("poses")
net = MLPClassifier(hidden_layer_sizes=(32,), max_iter=600, random_state=1).fit(numbers, labels)

# STEP 2: convert it to ONNX: give one example input so it knows the shape (12 decimal numbers)
example = np.array(numbers[:1], dtype=np.float32)
onnx_model = to_onnx(net, example, options={"zipmap": False})
os.makedirs("models", exist_ok=True)
with open("models/poses.onnx", "wb") as f:
    f.write(onnx_model.SerializeToString())
print(f"saved models/poses.onnx: {os.path.getsize('models/poses.onnx') / 1024:.1f} KB")

# STEP 3: in a booth we predict ONE pose at a time: time 200 single predictions with each engine
session = onnxruntime.InferenceSession("models/poses.onnx")
name = session.get_inputs()[0].name
one = np.array(numbers[:1], dtype=np.float32)
session.run(None, {name: one})                          # warm up both engines once
net.predict(one)
t0 = time.time()
for _ in range(200):
    session.run(None, {name: one})
onnx_ms = (time.time() - t0) / 200 * 1000
t0 = time.time()
for _ in range(200):
    net.predict(one)
sk_ms = (time.time() - t0) / 200 * 1000

# STEP 4: the same answers for every example? And the time for one prediction
onnx_answers = session.run(None, {name: np.array(numbers, dtype=np.float32)})[0]
sk_answers = net.predict(numbers)
same = 0
for k in range(len(sk_answers)):
    same = same + (onnx_answers[k] == sk_answers[k])
print(f"same answer for {same} of {len(sk_answers)} examples")
print(f"one prediction: scikit-learn {sk_ms:.3f} ms, ONNX Runtime {onnx_ms:.3f} ms")
