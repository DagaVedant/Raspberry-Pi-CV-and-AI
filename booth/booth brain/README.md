# The Booth Brain

I built a mini project that runs a photo booth as a small state machine, driven by motion and gestures. I ran it on a recording of me.

## How It Works

- The program measures how much moved between frames, by comparing blurred grey versions.
- It waits in IDLE, and moves to READY when more than 1 percent of the picture moves.
- In READY, a thumbs up starts a 3 second COUNTDOWN with a big number drawn on screen.
- When the countdown ends it saves a photo and shows it in the SHARE state.
- After 4 seconds in SHARE it returns to IDLE and waits for the next person.
- Every state change is printed with the time it happened.

## Result

I ran it on a recording of me. A thumbs up started the countdown, the booth took the photo and then reset:

```
  2.1 s  IDLE -> READY
 17.7 s  READY -> COUNTDOWN
 20.7 s  COUNTDOWN -> SHARE
 24.8 s  SHARE -> IDLE
 24.9 s  IDLE -> READY
```

![The countdown starting after my thumbs up](images/countdown.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "booth/booth brain/code/main.py"
```
