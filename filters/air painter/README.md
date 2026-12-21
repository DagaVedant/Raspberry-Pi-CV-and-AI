# Air Painter

In this mini project I made a canvas that I can draw on by waving a pen in front of the camera.

## How It Works

- A colour mask finds the green pen cap in each picture.
- The centre of the biggest green blob is the brush position.
- A thick white line is drawn on a black canvas from the last position to the new one.
- The canvas is mixed into the camera picture so I can see what I paint.
- A clear button empties the canvas.

## Result

I ran it on a recording where I moved a green marker. It painted 10 points, and the line is short and angular because the marker was only picked up part of the time.

![The line I painted with the green marker](images/painted.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/air painter/code/main.py"
```
