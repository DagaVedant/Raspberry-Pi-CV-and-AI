# Manual Adjustment

I added four sliders to a live camera view, so I can set brightness, contrast, gamma and
saturation by hand and see the change at once.

## How It Works

- The program shows the live picture of a book and a cup on a desk next to the adjusted version.
- Four sliders set brightness, contrast, gamma and saturation.
- Contrast and brightness are combined in one step: new value = old value x contrast + brightness.
- Gamma uses a table of 256 values that is worked out once and then applied to every pixel.
- Saturation is changed in the HSV colour space, so the colours keep their hue.

## Result

![A book and a cup on a desk, before on the left and after the manual adjustment on the right](images/before-after.png)

I set brightness 15, contrast 1.3, gamma 0.8 and saturation 1.3 by hand. The picture went
from an average light of 60 to 106.

```
brightness 15, contrast 1.3, gamma 0.8, saturation 1.3
average light: before 60, after 106
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "automate/manual adjustment/code/main.py"
```
