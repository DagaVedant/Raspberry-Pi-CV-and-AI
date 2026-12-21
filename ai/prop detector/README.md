# Prop Detector

I built a mini project that spots the everyday objects the photo booth reacts to. I ran it on a recording of me holding things.

## How It Works

- The program loads the YOLO object detection model, about 6 MB.
- Every frame is checked for objects, keeping only answers the model is at least 40 percent sure about.
- Each detection gets a box with its name and confidence drawn on the picture.
- Props on the list (cup, cell phone, sports ball, book, teddy bear, bottle, umbrella, backpack) get an orange box and a star, everything else is grey.
- It counts how often each kind of object was seen and prints the totals at the end.

## Result

I ran it on a recording of me holding things. Summed over all pictures it saw:

```
person       96
cell phone   35
laptop       1
```

The phone was found correctly, but my cup was also labelled a cell phone. The star is drawn with OpenCV because the sticker picture the program expected was missing.

![My phone boxed and starred as a cell phone](images/phone.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "ai/prop detector/code/main.py"
```
