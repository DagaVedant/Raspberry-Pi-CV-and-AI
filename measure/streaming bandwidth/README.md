# Streaming Bandwidth

I measured how much network data a picture stream needs at different sizes
and JPEG qualities.

## How It Works

- The program takes one picture with the camera.
- It resizes the picture to three widths: 320, 640 and 1280 pixels.
- Each size is saved as JPEG at qualities 90, 70 and 40.
- It turns each file size into bits and multiplies by 15 or 30 pictures per second.
- The result is the network data rate that the stream would need.

## Result

Size and quality change the data rate a lot. The biggest picture at quality 90
needs 35.52 Mbit/s at 30 fps, while 640 x 480 at quality 70 needs only
7.34 Mbit/s. The program also prints a tip: 640 x 480 at quality 70 is a good
booth preview, and the photo itself can be saved at full size.

| Size | Quality | KB per picture | Mbit/s at 15 fps | Mbit/s at 30 fps |
|---|---|---|---|---|
| 320 x 240 | 90 | 20.2 | 2.48 | 4.97 |
| 320 x 240 | 70 | 11.1 | 1.36 | 2.73 |
| 320 x 240 | 40 | 7.5 | 0.92 | 1.83 |
| 640 x 480 | 90 | 55.9 | 6.87 | 13.74 |
| 640 x 480 | 70 | 29.9 | 3.67 | 7.34 |
| 640 x 480 | 40 | 19.8 | 2.44 | 4.88 |
| 1280 x 960 | 90 | 144.5 | 17.76 | 35.52 |
| 1280 x 960 | 70 | 84.7 | 10.41 | 20.82 |
| 1280 x 960 | 40 | 55.4 | 6.81 | 13.62 |

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/streaming bandwidth/code/main.py"
```
