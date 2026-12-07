# Photo Effects on a Raspberry Pi

These mini projects change how a Raspberry Pi camera picture looks: colours, filters, frames and photo capture.

## The App

`main.py` puts these together: colour pop, hue shift, cartoon, sketch, vintage, blur, sharpen, invisibility cloak and booth frame in one page, with a countdown before each photo.

```bash
python3 main.py
```

Then open port 8080 of the Pi in a browser to pick modes and press the buttons. It reads the camera the same
way the mini projects do (see Running Them below).

I tested it on a Raspberry Pi 5 in Docker with recorded clips, not with the live camera.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [Color Channels](color-channels) | Swaps and isolates the colour channels. |
| [Hue Shift](hue-shift) | Turns every colour around the colour wheel. |
| [Booth Frame](booth-frame) | Draws a frame and banner on the picture. |
| [Color Pop](color-pop) | Keeps one colour and greys out the rest. |
| [Countdown Capture](countdown-capture) | Counts down and takes a photo. |
| [Photo Strip](photo-strip) | Joins four photos into a strip. |
| [Blur and Sharpen](blur-and-sharpen) | Blurs and sharpens, with a sharpness score. |
| [Cartoon and Sketch](cartoon-and-sketch) | Makes a cartoon and a pencil sketch. |
| [Vintage Filter](vintage-filter) | Adds a sepia tone and dark corners. |
| [Boomerang](boomerang) | Records two seconds and plays them forwards and backwards. |
| [Slow Motion and Time-Lapse](slow-motion-and-time-lapse) | Makes a fast and a slow video from one recording. |
| [Invisibility Cloak](invisibility-cloak) | Makes a red cloth show the room behind it. |

## Highlights

![A red towel turning invisible: camera on the left, output on the right](invisibility-cloak/images/cloak.gif)

![The picture as a cartoon next to the original](cartoon-and-sketch/images/cartoon.png)

![Only yellow kept in colour](color-pop/images/yellow.png)

## Running Them

Start the camera server first and leave it running:

```bash
sudo apt install python3-picamera2 python3-flask python3-opencv python3-httpx
CAMERA_PROFILE=indoor python3 camera/app.py
```

Each mini project then has its own run command in its README. I ran these on a
Raspberry Pi 5 inside Docker with Python 3.11. The apt command above has not been
tried on its own yet.
