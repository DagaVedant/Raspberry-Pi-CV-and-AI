# Speed Against Picture Size

I timed an object detector on the same street photo at four sizes, to see what I give up for speed.

## How It Works

- The YOLO11n model looks for objects in a street photo that came with the project.
- The photo is processed at sizes 160, 320, 480 and 640.
- Each size gets one warm-up run, then ten timed runs, and the fastest one is kept.
- The program counts how many people were found at each size.

## Result

| Size | Time per Picture | Pictures per Second | People Found |
|---|---|---|---|
| 160 | 32 ms | 31.4 | 3 |
| 320 | 88 ms | 11.4 | 4 |
| 480 | 183 ms | 5.5 | 3 |
| 640 | 297 ms | 3.4 | 4 |

Size 320 found as many people as size 640 and was more than three times faster.

## How to Run

With Python 3.11, from the repo folder:

```bash
pip install -r requirements.txt
python3 "measure/speed vs picture size/code/main.py" --source your_clip.mp4 --test
```
