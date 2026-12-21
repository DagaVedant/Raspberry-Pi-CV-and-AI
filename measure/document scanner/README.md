# Document Scanner

In this mini project I made a scanner that straightens a photographed page and gives it a clean scanned look.

## How It Works

- A threshold makes the page the biggest bright shape, and its biggest outline is the page.
- The outline is simplified to 4 corners, which are sorted into top-left, top-right, bottom-right and bottom-left.
- A perspective transform stretches the tilted page onto an upright A4 shape.
- An adaptive threshold gives the straightened page a clean black and white scanned look.

## Result

I ran it on a drawn test page that is not in this repo. With my own page held in the room it picked up 7 corners instead of 4, because the bright wall merged with the page.

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "measure/document scanner/code/main.py"
```
