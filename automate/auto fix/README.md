# Auto Fix

I wanted the program to fix a dark or tinted picture on its own, without me moving any
sliders. I wrote three simple rules and tried them on my desk.

## How It Works

- Auto-levels stretches a dark picture so the darkest and brightest pixels use the whole range.
- Auto-gamma works out a gamma value that turns the average light of the picture into middle grey.
- Grey-world balancing assumes a scene should average out to grey and pulls the blue, green and red averages together.
- The three rules run one after another: auto-levels, then auto-gamma, then grey-world.
- In the live view of a book and a cup on a desk, one button switches the auto fix on and off.

## Result

The live view with the auto fix switched off and on:

![The live book and cup scene with the auto fix off](images/live-off.jpg)

![The live book and cup scene with the auto fix on, so the picture is brighter and colour balanced](images/live-on.jpg)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "automate/auto fix/code/main.py"
```
