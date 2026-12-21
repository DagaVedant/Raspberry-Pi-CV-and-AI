# Face Stickers

In this mini project I made a program that puts fun stickers on every face in the picture.

## How It Works

- I pick a look to place: sunglasses, party hat, crown, or everything.
- The program finds every face and the position of its two eyes.
- It measures the distance between the eyes and sizes the sunglasses sticker from it.
- The hat and crown are placed above the head, also sized from the face.
- It shows every picture with the stickers on it, and saves the pictures where I chose everything.

## Result

I ran it on a recording of me. Stickers were placed in 525 pictures, and my eyes were 170 pixels apart. I moved the party hat higher and made it smaller, because it covered my face.

![My face wearing sunglasses, a party hat and a crown sticker at the same time](images/stickers.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/face stickers/code/main.py"
```
