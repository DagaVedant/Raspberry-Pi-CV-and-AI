# Gesture Shutter

I built a mini project that takes photos and changes filters using only hand gestures. I ran it on a recording of me making hand gestures.

## How It Works

- The program cycles through four filters: none, grey, warm and cool.
- Every frame, the gesture helper reports which hand sign it sees and how sure it is.
- If a thumbs up is held for 8 frames in a row, the program saves a photo.
- If a victory sign is held for 8 frames in a row, the filter moves to the next one.
- The current gesture, its confidence and the active filter are written on the picture.

## Result

Run on a recording of me making hand gestures. One photo was taken and the filter changed to grey:

```
thumbs up -> photo 1
victory -> filter: grey
photos taken: 1; filter now: grey
```

![The gesture shutter window with a thumbs up detected](images/thumbs-up.png)

![The gesture shutter window with the victory sign detected](images/victory.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "automate/gesture shutter/code/main.py"
```
