# Low Light Boost

I compared two ways to brighten a dark live picture: a plain multiply and a smarter
recipe that first calms the grain and then adds contrast tile by tile.

## How It Works

- The program keeps the last 8 pictures and averages them into one calm picture, which removes some grain.
- Only the brightness channel is changed, so the colours stay the same.
- The simple way multiplies the brightness of the newest picture by 3.
- The smart way multiplies the brightness by 2.5 and then adds contrast in small tiles with CLAHE on an 8 x 8 grid.
- The two pictures are shown side by side in the browser.
- The program measures the grain of both results with a Laplacian filter.

## Result

![A book and a cup on a desk in the dark: the original picture on the left, the plain brightening in the middle and the smart boost on the right](images/low-light.png)

Both pictures come out about as bright (47 against 49), but the smart one has less grain
(11.3 against 12.5), because averaging the pictures first calms the grain down.

```
brightness: simple 49, smart 47
grain:      simple 12.5, smart 11.3
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "automate/low light boost/code/main.py"
```
