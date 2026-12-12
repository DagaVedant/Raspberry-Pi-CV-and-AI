# Brightness Meter

I measured how bright the camera picture is, and how much of it is lost in black or burnt to white.

## How It Works

- The program turns each picture into gray, one number from 0 to 255 per pixel.
- The average of those numbers is the brightness.
- It counts the pixels that are almost black and almost white.
- It draws a bar on the picture that is as long as the brightness.

## Result

The only lamp was a monitor showing a white screen. Over 60 pictures the darkest average was 61
and none of the picture was burnt out.

![A book and a cup on a desk with the brightness reading of 61 and a yellow bar](images/live.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/brightness meter/code/main.py"
```
