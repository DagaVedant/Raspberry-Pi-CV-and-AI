# Frame Rate

I timed how long the picture processing takes on the Pi, so I know how many
pictures per second each kind of work allows.

## How It Works

- The program takes pictures from the camera one after another.
- For each picture it picks a size and an amount of blur, then does that work on the picture.
- It times only the processing, from the start of the work to the end of it.
- It divides 1000 ms by the time to get the pictures per second that the work allows.
- It prints a table with the time and the fps for every combination.

## Result

These times only measure the processing of the pictures on the Pi, not the
camera. A small picture with no extra work is very fast, while a heavy blur on
a big picture is the slowest.

| Size and work | ms per picture | Up to fps |
|---|---|---|
| 320 x 240, none | 1.2 | 867 |
| 320 x 240, blur | 2.5 | 394 |
| 320 x 240, heavy blur | 8.0 | 126 |
| 640 x 480, none | 1.9 | 517 |
| 640 x 480, blur | 4.1 | 246 |
| 640 x 480, heavy blur | 17.9 | 56 |
| 1280 x 960, none | 2.6 | 378 |
| 1280 x 960, blur | 12.1 | 83 |
| 1280 x 960, heavy blur | 74.8 | 13 |

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/frame rate/code/main.py"
```
