# Tracking and Detection on a Raspberry Pi

These mini projects find and follow things in a Raspberry Pi camera picture with OpenCV: colours, shapes, markers and motion.

## The App

`main.py` puts these together: candy counter, shape naming, AR marker card, motion alarm, line crossing counter, ghost trails and air painter as modes of one page.

```bash
python3 main.py
```

Then open port 8080 of the Pi in a browser to pick modes and press the buttons. It reads the camera the same
way the mini projects do (see Running Them below).

I tested it on a Raspberry Pi 5 in Docker with recorded clips, not with the live camera.
The test clip was not made for every mode, so I checked that each mode runs, not how accurate it is.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [Count the Candies](candy-counter) | Counts candies of each colour. |
| [Shape Naming Game](shape-naming-game) | Names shapes from their corners. |
| [AR Marker Card](ar-marker-card) | Puts a hat on a printed marker. |
| [Motion Alarm](motion-alarm) | Wakes up when something moves. |
| [Line Crossing Counter](line-crossing-counter) | Counts things crossing a line. |
| [Ghost Trails](ghost-trails) | Leaves fading trails behind movement. |
| [Air Painter](air-painter) | Draws by moving a green object. |
| [Document Scanner](document-scanner) | Flattens a photographed page. |
| [Your Photo on a Billboard](photo-on-a-billboard) | Bends the camera picture onto a billboard. |

## Highlights

![A party hat following a printed marker](ar-marker-card/images/hat.png)

![Moving pixels painted red](motion-alarm/images/motion.png)

## Running Them

Start the camera server first and leave it running:

```bash
sudo apt install python3-picamera2 python3-flask python3-opencv python3-httpx
CAMERA_PROFILE=indoor python3 camera/app.py
```

Each mini project then has its own run command in its README. I ran these on a
Raspberry Pi 5 inside Docker with Python 3.11. The apt command above has not been
tried on its own yet.
