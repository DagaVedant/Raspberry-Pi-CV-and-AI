# Blur and Sharpen

I compared a blurred picture, the original picture and a sharpened picture from the same
camera frame. I also measured how sharp each of them is.

## How It Works

- A slider sets the blur size from 1 to 51, and the program makes the size an odd number.
- The blurred picture is made with a Gaussian blur of that size.
- The sharpened picture uses a small 3 x 3 kernel: 5 times the pixel minus its 4 neighbours.
- All three pictures are shown side by side in the browser.
- The program measures the sharpness by counting how strong the edges are in each picture.

## Result

![The book and the cup on the desk shown three times side by side: blurred on the left, the original in the middle and sharpened on the right](images/blur-sharpen.png)

Sharpening makes the picture much crisper (815 against 65 for the original), while the blur
removes almost all edges (4).

```
sharpness  blurred 4   original 65   sharpened 815
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/blur and sharpen/code/main.py"
```
