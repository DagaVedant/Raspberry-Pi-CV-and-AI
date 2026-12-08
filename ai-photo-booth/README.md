# AI Photo Booth on a Raspberry Pi

These mini projects make a photo booth's models faster and its behavior dependable.

## The App

`main.py` puts these together: a booth that waits for someone, counts down on a thumbs up or a button press, takes a filtered photo and lists it in a gallery with QR codes on port 8081.

```bash
python3 main.py
```

Then open port 8080 of the Pi in a browser to pick modes and press the buttons. It reads the camera the same
way the mini projects do (see Running Them below).

I tested it on a Raspberry Pi 5 in Docker with recorded clips, not with the live camera.
I tested the booth states and the gallery pages separately, and I have not scanned a QR code from a phone.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [ONNX Export](onnx-export) | Runs a pose model in a faster engine. |
| [Model Quantization](model-quantization) | Makes an image classifier about four times smaller. |
| [QR Code Gallery](qr-code-gallery) | Shows photos with a QR code to download each one. |
| [Booth State Logic](booth-state-logic) | Follows one visit through the booth's states. |
| [Reliability Testing](reliability-testing) | Checks the booth's rules over 100 random visits. |
| [Speed Against Picture Size](speed-vs-picture-size) | Times a detector at four picture sizes. |
| [Booth Statistics](booth-statistics) | Publishes booth counts over MQTT. |

## Highlights

The results are written up in each mini project's folder.

## Running Them

Start the camera server first and leave it running:

```bash
sudo apt install python3-picamera2 python3-flask python3-opencv python3-httpx
CAMERA_PROFILE=indoor python3 camera/app.py
```

Each mini project then has its own run command in its README. I ran these on a
Raspberry Pi 5 inside Docker with Python 3.11. The apt command above has not been
tried on its own yet.
