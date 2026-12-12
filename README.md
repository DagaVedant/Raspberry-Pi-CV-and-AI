# Pi Computer Vision and AI

64 mini projects I built on a Raspberry Pi 5 with its camera. Each one is a small program that changes, measures, tracks or recognises what the camera sees, and shows its picture in a browser.

Browse them on the [website](https://dagavedant.github.io/pi-computer-vision-and-ai/), one page per theme. [TEXTBOOK.md](TEXTBOOK.md) links each project to the textbook lab it came from.

| Theme | Folder | Mini projects |
|---|---|---|
| Filters: change how the picture looks | [filters](filters) | 17 |
| Measure: measure what the camera sees | [measure](measure) | 13 |
| Automate: let the camera decide | [automate](automate) | 12 |
| AI: teach it, then test it | [ai](ai) | 17 |
| Booth: the finished photo booth | [booth](booth) | 5 |

Every mini project is a folder with a README, `code/main.py`, and its pictures. Each is rated Easy, Medium or Hard on the website and in its README.

## Run one

```bash
pip install -r requirements.txt
python3 "filters/blur and sharpen/code/main.py"
```

Shared code lives at the root: `camera_utils.py` and the `camera/` service. It reads `CAMERA_URL` (default `http://localhost:8090`) and `OLLAMA_URL` (default `http://localhost:11434`); set them if the camera or the local AI runs elsewhere, for example in Docker. The `apps/` folder holds the combined versions of each earlier group of projects.

## Launcher

`launcher.py` serves a menu page with a card for every mini project. Click a card to run it and see its camera view and controls on the same page. One project runs at a time.

```bash
python3 camera/app.py     # in one terminal
python3 launcher.py       # in another, then open http://<pi-address>:8000
```

To try it without a camera, add `--app-args "--source some-video.mp4"`.

## Website

The site in `site/` is built by `python tools/build_site.py` and published with GitHub Pages.
