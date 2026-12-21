# Hue Shift

I wanted to change all the colors in a picture at once by moving them around the color wheel.
I added two sliders so I can shift the hue and change the saturation live.

## How It Works

- The program changes the picture from blue, green, red into hue, saturation and value.
- A slider adds a fixed amount to the hue of every pixel.
- The hue wraps around, so a shift past the end comes back to the start.
- A second slider multiplies the saturation to make the colors stronger or weaker.
- The changed picture is shown side by side with the original.

## Result

![The original picture on the left and the hue-shifted picture on the right](images/hue-shift.png)

I shifted the hue by 60 steps, which is 120 degrees, and left the saturation unchanged.

```
hue shift 60 (= 120 degrees), saturation x1.0
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/hue shift/code/main.py"
```
