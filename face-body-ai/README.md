# Face and Body AI on a Raspberry Pi

These mini projects use small AI models on a Raspberry Pi to read faces, hand signs and objects.

## The App

`main.py` puts these together: auto-framing, face stickers, smile shutter, blink and smile counter, gesture shutter and prop detector as modes of one page.

```bash
python3 main.py
```

Then open port 8080 of the Pi in a browser to pick modes and press the buttons. It reads the camera the same
way the mini projects do (see Running Them below).

I tested it on a Raspberry Pi 5 in Docker with recorded clips, not with the live camera.
The prop detector needs its model file in `prop-detector/models`. I have not tested downloading it from nothing.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [Auto-Framing](auto-framing) | Zooms to keep a face in frame. |
| [Face Stickers](face-stickers) | Adds sunglasses, a hat and a crown. |
| [Smile Shutter](smile-shutter) | Takes a photo when you smile. |
| [Blink and Smile Counter](blink-and-smile-counter) | Counts blinks and smiles. |
| [Gesture Shutter](gesture-shutter) | Controls the camera with hand signs. |
| [The Booth Brain](booth-brain) | Runs a booth as a set of states. |
| [What Is It](what-is-it) | Names the thing in front of the camera. |
| [Confidence and Mistakes](confidence-and-mistakes) | Shows how sure the model is when wrong. |
| [Prop Detector](prop-detector) | Finds objects and marks them. |

## Highlights

![Sunglasses, a party hat and a crown on a face](face-stickers/images/stickers.png)

## Running Them

Start the camera server first and leave it running:

```bash
sudo apt install python3-picamera2 python3-flask python3-opencv python3-httpx
CAMERA_PROFILE=indoor python3 camera/app.py
```

Each mini project then has its own run command in its README. I ran these on a
Raspberry Pi 5 inside Docker with Python 3.11. The apt command above has not been
tried on its own yet.
