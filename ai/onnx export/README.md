# ONNX Export

I converted a small pose neural network to the ONNX format, and checked that it
gives the same answers as scikit-learn but runs much faster.

## How It Works

- The network is trained on 200 saved poses, where each pose is 12 numbers.
- One example input is shown to the converter so it knows the shape of the data.
- The model is saved as a single file, `models/poses.onnx`.
- Like a real photo booth, both engines predict one pose at a time, and 200 single predictions are timed with each.
- The exported model's answers are compared with scikit-learn's for every example.

## Result

```
saved models/poses.onnx: 3.3 KB
same answer for 200 of 200 examples
one prediction: scikit-learn 0.258 ms, ONNX Runtime 0.023 ms
```

The exported model gives exactly the same answers as the original on all 200
poses, and a single prediction takes about 0.02 ms with ONNX Runtime instead of
about 0.26 ms with scikit-learn. The whole model file is only 3.3 KB.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/onnx export/code/main.py" --test
```
