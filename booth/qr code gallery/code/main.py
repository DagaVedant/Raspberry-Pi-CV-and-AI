"""
QR Code Gallery
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import glob
import socket

import cv2
from flask import Flask, send_file

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the photo folder and this Pi's address on the network
ev.start("Gallery with QR codes")
FOLDER = "data/photos"
if ev.is_test():
    FOLDER = "data/test_photos"
NAME = os.environ.get("PI_HOSTNAME", socket.gethostname())   # override if the Pi has another hostname
ADDRESS = f"http://{NAME}.local:8080"
app = Flask(__name__)


# STEP 2: a QR code is a picture of a web address. OpenCV can make one
def make_qr(text, path):
    qr = cv2.QRCodeEncoder.create().encode(text)
    cv2.imwrite(path, cv2.resize(qr, (180, 180), interpolation=cv2.INTER_NEAREST))


# STEP 3: four web routes: the gallery, one photo, its QR code, and delete a photo
def gallery():
    html = "<h1>Photo booth</h1><p>Scan a code to get your photo.</p>"
    for path in sorted(glob.glob(FOLDER + "/*.jpg"), reverse=True)[:20]:
        name = os.path.basename(path)
        make_qr(f"{ADDRESS}/photo/{name}", f"data/qr_{name}.png")
        html = html + f'<div><img src="/photo/{name}" width=240><img src="/qr/{name}"> <a href="/delete/{name}">delete</a></div>'
    return html


def photo(name):
    return send_file(os.path.abspath(os.path.join(FOLDER, os.path.basename(name))))


def qr(name):
    return send_file(os.path.abspath(f"data/qr_{os.path.basename(name)}.png"))


def delete(name):
    os.remove(os.path.join(FOLDER, os.path.basename(name)))
    return "deleted. <a href='/'>back</a>"


app.add_url_rule("/", "gallery", gallery)
app.add_url_rule("/photo/<name>", "photo", photo)
app.add_url_rule("/qr/<name>", "qr", qr)
app.add_url_rule("/delete/<name>", "delete", delete)

# STEP 4: run the web server (or, in a test: build the page once and read one QR code back)
if not ev.is_test():
    app.run(host="0.0.0.0", port=8080)
elif not glob.glob(FOLDER + "/*.jpg"):
    raise SystemExit("no photos in " + FOLDER + " yet")
else:
    page = app.test_client().get("/").get_data(as_text=True)
    print("photos in the gallery:", page.count("<div>"))
    newest = os.path.basename(sorted(glob.glob(FOLDER + "/*.jpg"))[-1])
    text, _, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(f"data/qr_{newest}.png"))
    print("a QR code reads back as:", text)
