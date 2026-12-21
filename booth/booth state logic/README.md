# Booth State Logic

I walked a made-up visitor through the photo booth one second at a time and
printed every moment when the booth changed state.

## How It Works

- One visit is one line per second that says whether a person moves, stands,
  shows a gesture or presses a button.
- The booth brain reads each line and picks the next state and the action.
- The booth starts in IDLE and moves to READY when it senses someone.
- A thumbs up gesture starts a countdown, and after the countdown the booth
  takes a photo.
- When nobody is there for a while, the booth goes back to IDLE and shows the
  attract screen.
- Only the seconds where something changes get printed.

## Result

```
second  2: senses {'motion': True, 'person': True, 'gesture': 'none', 'button': False, 'nobody_for': 0}
           IDLE -> READY
second  5: senses {'motion': False, 'person': True, 'gesture': 'thumbs_up', 'button': False, 'nobody_for': 0}
           READY -> COUNTDOWN   start countdown
second  8: senses {'motion': False, 'person': True, 'gesture': 'none', 'button': False, 'nobody_for': 0}
           COUNTDOWN -> SHARE   take photo
second 16: senses {'motion': False, 'person': True, 'gesture': 'none', 'button': False, 'nobody_for': 0}
           SHARE -> READY
second 38: senses {'motion': False, 'person': False, 'gesture': 'none', 'button': False, 'nobody_for': 21}
           READY -> IDLE   show attract screen
visit over after 40 seconds: 1 photo, booth back in IDLE
```

The visit lasts 40 seconds. The booth senses the visitor, takes one photo
after the countdown, and returns to IDLE after the visitor leaves.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "booth/booth state logic/code/main.py" --test
```
