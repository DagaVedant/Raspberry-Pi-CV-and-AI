# Cartoon and Sketch

I made two ways to turn the live camera picture into art: a cartoon look and a pencil
sketch. A choice in the browser switches between the two.

## How It Works

- The cartoon first smooths the picture, but only between similar colours, so flat areas
  stay flat.
- Then it finds the dark edges in a grey copy of the picture and turns them into black lines.
- The lines and the smooth picture are combined into the cartoon.
- The pencil sketch divides the grey picture by a blurred, inverted copy of itself.
- Both results are saved next to the original picture.

## Result

![The book and the cup on the desk, the original picture on the left and the cartoon version on the right](images/cartoon.png)

![The book and the cup on the desk, the original picture on the left and the pencil sketch version on the right](images/sketch.png)

The program saved two pictures from the same camera frame: the original next to the cartoon,
and the original next to the pencil sketch.

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/cartoon and sketch/code/main.py"
```
