# Line Crossing Counter

In this mini project I made a counter for things that cross a line in front of the camera.

## How It Works

- A background model learns what is "not moving" in the scene.
- Moving blobs bigger than 400 pixels each get a centre point.
- Every new centre is matched to the nearest centre from the last picture, close enough to be the same object.
- If that centre moved from one side of the line to the other, the down or up count goes up.

## Result

I ran it on the supplied test video, not on me. It counted 3 crossings down and 2 crossings up.

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "measure/line crossing counter/code/main.py"
```
