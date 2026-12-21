# Noise Measurement

I wanted a single number that says how grainy a dark picture is. I measured it in two settings
of the camera: a short exposure with high gain, and a long exposure with low gain.

## How It Works

- The program compares each picture with the previous one.
- Since the scene is still, any difference between the two pictures is mostly grain.
- It measures how spread out those differences are (the standard deviation).
- It divides by about 1.41, because two noisy pictures were compared.
- The current noise and the light level are written on the picture, and the average is printed at the end.

## Result

The pictures show a book and a cup on a desk in a dark room. Below 2 counts as clean and above
6 counts as grainy, so both runs are clean, but the long exposure is calmer (0.7 against 1.1).

| Run | Average noise | Average light |
|---|---|---|
| Gain 2, 800 ms | 0.7 | 14 |
| Gain 16, 100 ms | 1.1 | 14 |

![Grainy picture of a book and a cup on a desk in a dark room, taken with gain 2 and a long 800 ms exposure](images/gain2.png)

![Grainy picture of a book and a cup on a desk in a dark room, taken with gain 16 and a short 100 ms exposure](images/gain16.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/noise measurement/code/main.py"
```
