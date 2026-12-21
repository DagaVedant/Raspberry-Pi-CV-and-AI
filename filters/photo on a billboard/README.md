# Your Photo on a Billboard

In this mini project I made a program that puts my camera picture onto a slanted billboard.

## How It Works

- The program draws a plain dark wall and marks the 4 corners of a slanted billboard on it.
- The corners of the camera picture are mapped onto the billboard's corners with a perspective transform.
- The bent photo is pasted into the billboard area using a mask of its shape.

## Result

I ran it on a recording of me smiling. The billboard area is 41101 pixels.

![My camera picture bent onto a slanted billboard on a dark wall](images/billboard.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/photo on a billboard/code/main.py"
```
