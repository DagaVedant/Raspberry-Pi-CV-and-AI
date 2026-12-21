# Motion Alarm

In this mini project I made an alarm that goes off when too much of the picture moves.

## How It Works

- Every picture is turned grey and blurred, so tiny flickers do not count.
- The difference from the previous picture marks the pixels that changed.
- A slider sets the alarm level, and when more than that share of the picture has moved, it wakes up.
- The moving pixels are painted red on the picture.

## Result

I ran it on a 15 second recording of me moving my hand. It woke up 7 times.

![The picture with the moving pixels painted red](images/motion.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "automate/motion alarm/code/main.py"
```
