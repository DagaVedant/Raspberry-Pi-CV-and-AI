# Model Quantization

I exported a small image classifier to ONNX, made an 8-bit copy of it, and
compared the two on size, speed and answers.

## How It Works

- The classifier starts as a normal PyTorch model and is exported to ONNX format.
- A second copy is quantized to 8-bit, so every weight is stored as a smaller number.
- Each photo is resized to 224 x 224 and turned into the numbers the model expects.
- Both models look at the same photos. My results below are from four example photos that are not in this repo.
- The program times each model and compares its best guess with the original's.

## Result

| Model | Size | Time per photo |
|---|---|---|
| yolo11n-cls.onnx | 11.3 MB | 9.3 ms |
| yolo11n-cls-int8.onnx | 3.0 MB | 8.8 ms |

```
same best guess for 3 of 4 photos; the original's answer in the top 5 for 4
```

The 8-bit copy is about four times smaller and just as fast. On all four
photos the small model kept the original's answer in its top 5, and on three
photos the best guess was exactly the same.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/model quantization/code/main.py" --test
```

Put a few `.jpg` photos in `ai/model quantization/photos` before running it.

The quantized model is saved to `ai/model quantization/models/yolo11n-cls-int8.onnx`.
