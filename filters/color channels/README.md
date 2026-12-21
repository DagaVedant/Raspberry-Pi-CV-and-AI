# Color Channels

I wanted to see what happens to a picture when I take it apart into its color channels and put
them back together in a different order. I tried three strange looks and saved one picture of
each.

## How It Works

- The program splits each picture into its three color channels: blue, green and red.
- Each channel on its own is a grey picture of how much of that color is in the scene.
- You choose a filter, and the program puts the channels back together in a new order.
- "swap red/blue" exchanges the blue and red channels, "alien" moves green into the blue
  place, red into the green place and blue into the red place, and "red only" keeps just
  the red channel and sets the other two to zero.
- The three channels are shown small, stacked, next to the result.

## Result

![The result with the red and blue channels swapped, so the colors look wrong](images/swap_red_blue.png)

![The result with the color channels rotated, giving an alien-looking picture](images/alien.png)

![The result keeping only the red channel, with blue and green set to zero](images/red_only.png)

I pointed the camera at a book and a cup on a desk. The average value of the three channels
was 63 for blue, 64 for green and 53 for red.

```
average blue, green, red: 63 64 53
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/color channels/code/main.py"
```
