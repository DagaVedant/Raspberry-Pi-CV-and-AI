# QR Code Gallery

I made a small web page that shows the photos on the Pi, each with a QR code
you can scan to get your photo.

## How It Works

- The program starts a small web server on the Pi.
- It reads the photo folder and shows up to 20 photos, newest first.
- For every photo it makes a QR code that holds the address of that photo's page.
- Each row shows the photo, its QR code, and a delete link.
- Scanning the code on a phone opens the photo in a browser, ready to save.

## Result

```
photos in the gallery: 3
a QR code reads back as: http://raspberrypi.local:8080/photo/photo_03.jpg
```

The test run put the three example photos that came with the project (not in this repo) into the
gallery. When the program reads one QR code back, it gives the web address of
the newest photo, so the code works.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "booth/qr code gallery/code/main.py"
```

The QR codes are saved to `booth/qr code gallery/data/` as `qr_<photo-name>.png`.
