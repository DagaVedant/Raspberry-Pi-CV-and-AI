# Air Digit Recognition

I trained a small neural network to read digits, and then asked it what the
example drawing that came with the mini project is.

## How It Works

- Each training digit is a small 8x8 picture stored as 64 numbers of ink darkness.
- The program trains a small neural network on most of the digits and keeps the rest aside to check.
- It cuts the example drawing down to a square around the ink.
- It shrinks that square to 8x8 and scales the numbers to 0 to 16, like the training digits.
- The network guesses a digit, and reports how sure it is and what its second guess is.

## Result

![The example drawing, white lines on black](images/air_drawing.png)

![The 8x8 picture the network sees, blown up](images/what_the_network_sees.png)

```
trained on 1347 digits; 97.6 % right on 450 new ones
you drew a 3 (73 % sure)
second guess: 7
```

The network gets 97.6 % of the 450 digits it never saw during training. On the
example drawing it guesses 3, but only 73 % sure, and its second guess is 7.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/air digit recognition/code/main.py" --test
```
