# AR Marker Card

In this mini project I made a party hat that sticks to a printed marker card, like a simple augmented reality trick.

## How It Works

- A detector finds markers from a family of 4 x 4 square markers, along with their corners and ID numbers.
- The 4 corners give the marker's centre and its width in pixels.
- A party hat sticker is placed centred on the marker, just above its top edge, and a little wider than the marker.
- A green outline is drawn around the marker and its ID number is written below it.
- An option can generate the marker image so it can be printed.

## Result

I ran it on a recording of me holding a printed marker. The marker was seen in 59 pictures, and its width at the end was 307 pixels.

![The printed marker with a party hat on top](images/hat.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/ar marker card/code/main.py"
```
