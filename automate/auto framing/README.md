# Auto-Framing

In this mini project I made a virtual camera that follows a face, like a webcam that keeps the person centred and zoomed in.

## How It Works

- The program looks at each picture from the recording and finds any faces in it.
- If it finds a face, it aims at the middle of the first face and picks a zoom level so the face fills about a third of the picture height.
- If nobody is in the picture, it zooms back out and looks at the centre.
- Each picture it only moves 10 % of the way towards the target, so the view glides instead of jumping.
- It then crops the area around the current aim point, keeps it inside the picture and enlarges it back to full size.

## Result

I ran it on a 53 second recording of me. It found a face in 795 pictures, and the final zoom was 1.00 while looking at (867, 473). Because I sat close to the camera, my face was already large and the zoom stayed at 1.00.

![The final auto-framed view, cropped around my face and enlarged back to full size](images/framed.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "automate/auto framing/code/main.py"
```
