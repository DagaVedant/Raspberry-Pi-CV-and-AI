# Face-Aware Exposure

In this mini project I made a program that brightens a dark picture just enough for the face inside it.

## How It Works

- It aims for a face brightness of 150, a little brighter than middle grey.
- It measures the grey brightness only inside the face box, not in the whole picture.
- It works out a gamma correction that moves the face's brightness up to the target.
- It applies the correction to the whole picture and checks the face's brightness afterwards.
- It draws a green box around the face and shows the before and after pictures side by side.

## Result

I ran it on a recording of me in dim light. The face brightness went from 46 to 144, against the target of 150, with a gamma of 0.31, and it fixed 150 pictures. The face got much brighter, but the wall behind me became washed out, because the whole picture is brightened.

![The dark picture and the brightened one side by side, with a green box around the face](images/before-after.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "automate/face aware exposure/code/main.py"
```
