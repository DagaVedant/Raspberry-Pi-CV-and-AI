# Invisibility Cloak

In this mini project I made a cloak that hides a red cloth, so only the room behind it shows.

## How It Works

- The first 30 pictures of the empty room are learned, and their median ignores anyone who passes by.
- A colour mask finds strong red in every new picture; only strong red counts as cloak, so skin is not picked up.
- Where the cloak is, the saved room is shown instead.
- The saved room's brightness is matched to the current picture, because the camera changed its exposure when the towel came in.

## Result

I ran it on a recording of me with a red towel. It learned the room from 30 pictures and hid the cloak in 240 pictures; at most 65 % of the picture vanished.

![The camera on the left and the output on the right](images/cloak.gif)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "filters/invisibility cloak/code/main.py"
```
