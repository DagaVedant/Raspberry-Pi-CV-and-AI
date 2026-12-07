# Camera Measurements on a Raspberry Pi

These mini projects put numbers on what a Raspberry Pi camera sees: grain, sharpness, file size and speed.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [Brightness Meter](brightness-meter) | Measures how bright the picture is. |
| [Exposure and Gain](exposure-and-gain) | Shows what the two camera settings do. |
| [Noise Measurement](noise-measurement) | Measures the grain at two camera settings. |
| [Night Mode](night-mode) | Averages several pictures to clean up a dark shot. |
| [Focus Measurement](focus-measurement) | Gives each picture a sharpness score. |
| [JPEG Compression](jpeg-compression) | Compares file size and damage at five qualities. |
| [Frame Rate](frame-rate) | Times the processing at three picture sizes. |
| [Streaming Bandwidth](streaming-bandwidth) | Works out the data rate of a picture stream. |

## Highlights

![Plain brightening on the left, night mode on the right](night-mode/images/comparison.png)

![Lettering at JPEG quality 95 and quality 10](jpeg-compression/images/quality-95-vs-10.png)

## Running Them

Start the camera server first and leave it running:

```bash
sudo apt install python3-picamera2 python3-flask python3-opencv python3-httpx
CAMERA_PROFILE=indoor python3 camera/app.py
```

Each mini project then has its own run command in its README. I ran these on a
Raspberry Pi 5 inside Docker with Python 3.11. The commands above and the `pip`
steps have not been tried on their own yet.
