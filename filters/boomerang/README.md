# Boomerang

In this mini project I made a boomerang clip that plays my movement forwards and backwards.

## How It Works

- A button starts the recording, and the pictures are collected while a REC label shows on screen.
- It stops after 30 pictures, which is 2 seconds at 15 fps.
- The clip plays forwards and backwards, and then that pair again.
- The finished clip is saved as an mp4 video at 15 fps.

## Result

I ran it on a recording of me waving my hand. It saved 1 clip with 120 pictures, 8.0 seconds long.

![The camera picture while it was recording](images/recording.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/boomerang/code/main.py"
```
