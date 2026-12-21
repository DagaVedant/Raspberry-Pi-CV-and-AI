# Count the Candies

In this mini project I made a program that counts how many candies of each colour are in front of the camera.

## How It Works

- Each colour (red, yellow, green, blue) has its own range of hues, and a mask picks out the pixels inside it.
- Only strong colours count, so the saturation has to be above 100.
- Blobs smaller than 300 pixels are ignored as specks.
- The counted outlines are drawn on the picture in their colour, and the numbers are written at the top.

## Result

I ran it on the supplied test picture, not on my own candy. It counted red 5, yellow 4, green 3 and blue 6, a total of 18.

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "measure/candy counter/code/main.py"
```
