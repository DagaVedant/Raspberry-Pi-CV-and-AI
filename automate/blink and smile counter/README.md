# Blink and Smile Counter

In this mini project I made a program that counts how many times I blink and smile in a video.

## How It Works

- The program finds the first face in each picture and reads its eye and smile scores.
- A blink counts as one when both eye scores go from open to closed, above 0.5, between one picture and the next.
- A smile counts the same way, when the smile score crosses 0.5 from below.
- Only the moment of the change is counted, so holding a blink or a smile does not add more counts.
- It draws the counts and the live scores on the picture as it runs.

## Result

I ran it on a 53 second recording of me, where I blinked slowly five times near the end. It saw a face in 771 pictures and counted 27 blinks and 2 smiles. The blink count is much higher than five, because normal blinks are counted too, and scores that hover around 0.5 can count more than once.

![The running blink and smile count with the live eye and smile scores on screen](images/counter.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "automate/blink and smile counter/code/main.py"
```
