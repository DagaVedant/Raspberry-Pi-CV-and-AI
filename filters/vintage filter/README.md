# Vintage Filter

I made the live camera picture look like an old photo, with sepia colours, darker corners
and film grain.

## How It Works

- A matrix changes every pixel into brownish sepia colours.
- A slider sets the vignette strength from 0 to 1.
- The vignette keeps the middle bright and makes the corners darker.
- Random film grain is added to every pixel, and the picture is kept within 0 to 255.
- The original and the vintage picture are shown side by side in the browser.

## Result

![The book and the cup on the desk, the original picture on the left and the vintage filter version on the right](images/vintage.png)

I ran it with the vignette at 0.6, so the corners are 40 % as bright as the middle. The
sepia colours and the grain make the picture look like an old print.

```
vignette strength 0.6: corners at 40 % brightness
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/vintage filter/code/main.py"
```
