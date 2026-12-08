# Auto Enhance on a Raspberry Pi

These mini projects make a Raspberry Pi camera picture look better, by hand, automatically and from examples.

## The App

`main.py` puts these together: manual sliders, auto fix, low light and face-aware exposure, shown before and after side by side.

```bash
python3 main.py
```

Then open port 8080 of the Pi in a browser to pick modes and press the buttons. It reads the camera the same
way the mini projects do (see Running Them below).

I tested it on a Raspberry Pi 5 in Docker with recorded clips, not with the live camera.
Low light and face-aware exposure can wash out a picture that is already fairly bright.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [Manual Adjustment](manual-adjustment) | Sets brightness, contrast, gamma and saturation by hand. |
| [Auto Fix](auto-fix) | Fixes dark and tinted pictures automatically. |
| [Low Light Boost](low-light-boost) | Compares two ways to brighten a dark picture. |
| [Learned Style](learned-style) | Predicts settings from example edits. |
| [Face-Aware Exposure](face-aware-exposure) | Brightens a dark picture for the face in it. |
| [AI Picks the Filter](ai-picks-filter) | Lets a local AI choose the filter. |

## Highlights

![The picture before and after manual adjustment](manual-adjustment/images/before-after.png)

## Running Them

Start the camera server first and leave it running:

```bash
sudo apt install python3-picamera2 python3-flask python3-opencv python3-httpx
CAMERA_PROFILE=indoor python3 camera/app.py
```

Each mini project then has its own run command in its README. I ran these on a
Raspberry Pi 5 inside Docker with Python 3.11. The apt command above has not been
tried on its own yet.
