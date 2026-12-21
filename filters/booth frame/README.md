# Booth Frame

I wanted to turn a picture into a photo booth style frame, like the ones you get at an event.
I drew a border, a banner with text, a date stamp and a small logo straight onto the picture.

## How It Works

- The program draws a thick border rectangle around the whole picture.
- It adds a filled banner at the bottom with the text "SCIENCE FAIR 2026" on it.
- It stamps the date and time from the computer's clock in the top corner.
- It draws a small logo from two circles and a line in the top corner.
- Every frame gets the same frame drawn on it before it is shown.

## Result

![The picture with a thick teal border, a banner reading SCIENCE FAIR 2026 at the bottom, a date and time stamp and a small circle logo](images/booth-frame.png)

The picture was 1280 x 720 pixels and the banner covered the bottom of the frame, from y = 650
to 720.

```
frame size 1280 x 720, banner from y = 650 to 720
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/booth frame/code/main.py"
```
