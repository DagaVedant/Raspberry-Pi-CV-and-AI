# Slow Motion and Time-Lapse

In this mini project I made two videos of one recording: one that plays slowly and one that plays fast.

## How It Works

- Every camera picture is kept in a list, and every tenth picture also goes into a second list.
- The time-lapse plays the second list at the normal 15 fps, so only every tenth moment is shown and time speeds up.
- The slow motion plays every picture at 4 fps, so the same moment takes much longer.
- The camera ran at about 15 pictures per second.

## Result

I ran it on a 15 second recording of me moving my hand. It recorded 225 pictures, 15.0 seconds of real time. The time-lapse had 22 pictures at 15 fps, so it was 1.5 seconds long. The slow motion had 225 pictures at 4 fps, so it was 56.2 seconds long.

![One of the pictures from the recording of my hand](images/hand.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/slow motion and time lapse/code/main.py"
```
