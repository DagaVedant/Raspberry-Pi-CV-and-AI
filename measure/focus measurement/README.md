# Focus Measurement

I wanted a program that can say whether a picture is sharp or blurry with one number. I watched
it run live on a desk scene.

## How It Works

- The program finds the edges in a picture, the places where brightness changes suddenly.
- A sharp picture has strong edges, so the edge numbers are spread out a lot.
- A blurry picture has soft edges, so its edge numbers are all similar.
- The score is how spread out the edge numbers are (the variance of the Laplacian).
- Live, it colors the picture green or red depending on whether the score is above a limit you
  set with a slider.

## Result

The live score of 52 is below the limit of 100, so
the program calls the picture too blurry, even though the lettering looks readable: a dim
picture has weak edges, so the limit has to suit the light.

```
last live score: 52, limit 100
```

![A book and a cup on a desk lit by a monitor, scored as too blurry with a red warning written on the picture](images/live.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/focus measurement/code/main.py"
```
