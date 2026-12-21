# Ghost Trails

In this mini project I made trails that follow my movement like a ghost.

## How It Works

- A running average of all the pictures so far acts as the program's memory.
- A fade slider sets how long a trail lasts; a small fade means a long memory.
- In ghost style the memory mixes in each new picture, and in light painting style it keeps the brightest value.

## Result

I ran it on a recording of me moving. With style ghost and fade 0.15, a trail lasts about 7 pictures.

![The trails left behind me while I moved](images/trails.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/ghost trails/code/main.py"
```
