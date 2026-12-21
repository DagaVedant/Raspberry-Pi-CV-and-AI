# Shape Naming Game

In this mini project I made a program that names the shapes it sees in front of the camera.

## How It Works

- A threshold turns the dark shapes on light paper into a mask, and Otsu picks the threshold level by itself.
- Shapes smaller than 1000 pixels are ignored.
- Each outline is simplified, and its number of corners is counted.
- It names a shape triangle, pentagon or hexagon by its corners, circle when it is very round, square or rectangle by how wide it is compared to its height, and anything else by how many corners it has.
- The name is written above each shape.

## Result

I ran it on a drawn test picture that is not in this repo. I also tried a printed page held in front of the camera: it named the hexagon but called other things 7 or 10 corners.

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "measure/shape naming game/code/main.py"
```
