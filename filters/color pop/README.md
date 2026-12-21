# Color Pop

I wanted to keep one color in a picture and turn everything else grey, the way some photos keep
a red heart in color. I tried it with three different colors.

## How It Works

- You choose one color to keep, such as red, yellow, green, blue, orange or purple.
- The program makes a mask of the pixels whose hue is in that color's range and that are
  colorful enough.
- The whole picture is turned grey.
- The colored pixels are copied back on top through the mask, like a stencil.
- The program measures and prints what share of the picture the color covers.

## Result

![The result keeping only yellow pixels in color over a grey picture](images/yellow.png)

![The result keeping only red pixels in color over a grey picture](images/red.png)

![The result keeping only blue pixels in color over a grey picture](images/blue.png)

I tried three colors on the live view of a book and a cup on a desk. Blue covered the most of
the picture at 13.5 %, then yellow with 3.8 % and red with 0.9 %.

```
last colour: yellow, 3.8 % of the picture
last colour: red, 0.9 % of the picture
last colour: blue, 13.5 % of the picture
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/color pop/code/main.py"
```
