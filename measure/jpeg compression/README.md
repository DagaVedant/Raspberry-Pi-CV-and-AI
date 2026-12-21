# JPEG Compression

I saved one photo as JPEG at five different qualities and compared the file
sizes, the errors and the pictures.

## How It Works

- The program takes one picture with the camera and prints its size in KB.
- It saves the same photo as JPEG at qualities 95, 75, 50, 25 and 10.
- For each file it measures the size and the average error against the original photo.
- It also saves the photo as PNG, which keeps every pixel exactly.
- Finally it cuts the middle of the picture out at quality 95 and at quality 10 and puts the two pieces side by side.

## Result

The photo shows a book and a cup on a desk taken with the
Raspberry Pi camera, with a white monitor screen as the lamp.

![The photo: a book and a cup on a desk taken with the Raspberry Pi camera](images/scene.jpg)

![The book's lettering after JPEG compression, zoomed in at quality 95 on the left and quality 10 on the right](images/quality-95-vs-10.png)

The raw photo is 2700 KB. A lower quality makes the file much smaller, but the
average error grows. PNG keeps every pixel exactly and is 1049.3 KB.

| Quality | File size | Smaller than raw | Average error |
|---|---|---|---|
| 95 | 144.6 KB | 19 x | 0.19 |
| 75 | 80.1 KB | 34 x | 0.86 |
| 50 | 47.7 KB | 57 x | 1.92 |
| 25 | 35.6 KB | 76 x | 2.87 |
| 10 | 24.5 KB | 110 x | 5.96 |

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/jpeg compression/code/main.py"
```
