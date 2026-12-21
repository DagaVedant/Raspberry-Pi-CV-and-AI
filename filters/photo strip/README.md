# Photo Strip

I made a photo booth that takes 4 square photos one by one and stacks them into a strip,
like the photo strips you get in a photo booth machine.

## How It Works

- Every camera picture is cut into a square from the middle of the frame.
- The square is made smaller, 300 x 300 pixels.
- Every press of the "snap" button adds one square to the strip, up to 4 squares.
- The screen shows how many squares are taken, like "2 / 4".
- When all 4 squares are in, each one gets a white border and they are stacked on top of
  each other into one strip.
- The finished strip is saved and the counter starts again from 0.

## Result

![The finished photo strip: 4 square photos of the book and the cup on the desk with white borders, stacked on top of each other](images/strip.png)

I pressed the snap button 4 times and the program made one strip. The 4 squares with their
white borders stack up to a strip 324 x 1296 pixels.

```
photo 1 of 4
photo 2 of 4
photo 3 of 4
photo 4 of 4
strip size: 324 x 1296
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/photo strip/code/main.py"
```
