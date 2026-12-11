# Pi Computer Vision and AI

64 mini projects I built on a Raspberry Pi 5 with its camera. Each one is a small program that changes, measures, tracks or recognises what the camera sees, and shows its picture in a browser.

The projects are grouped into eight topics. Open a topic folder for its README, or see the [website](https://dagavedant.github.io/pi-computer-vision-and-ai/) for a visual tour. [TEXTBOOK.md](TEXTBOOK.md) links each project to the textbook lab it came from.

| Topic | Mini projects |
|---|---|
| [Photo Effects](photo-effects) | 12 |
| [Camera Measurements](camera-measurements) | 8 |
| [OpenCV Tracking](opencv-tracking) | 9 |
| [Face and Body AI](face-body-ai) | 9 |
| [Auto Enhance](auto-enhance) | 6 |
| [Pose Learning](pose-learning) | 9 |
| [Local AI Assistant](local-ai-assistant) | 4 |
| [AI Photo Booth](ai-photo-booth) | 7 |

## Launcher

`launcher.py` serves a menu page with a card for every mini project. Click a card to run it and see its camera view and controls on the same page. One project runs at a time.

```bash
CAMERA_PROFILE=indoor python3 camera/app.py   # in one terminal, from a topic folder
python3 launcher.py                            # in another, then open http://<pi-address>:8000
```

To try it without a camera, add `--app-args "--source some-video.mp4"`.
