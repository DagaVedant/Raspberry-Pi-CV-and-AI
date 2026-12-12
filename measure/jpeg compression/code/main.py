"""
JPEG Compression
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
import numpy as np

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: one photo
ev.start("JPEG quality")
photo = ev.picture(test="selfie")
raw_kb = photo.size / 1024                 # every number takes 1 byte: width x height x 3
print(f"raw picture: {raw_kb:.0f} KB")

# STEP 2: save it at different qualities and measure each file
results = []
for quality in [95, 75, 50, 25, 10]:
    ok, data = cv2.imencode(".jpg", photo, [cv2.IMWRITE_JPEG_QUALITY, quality])
    kb = len(data) / 1024
    again = cv2.imdecode(data, cv2.IMREAD_COLOR)              # open the JPEG again
    error = np.mean(np.abs(again.astype(int) - photo.astype(int)))
    print(f"quality {quality:3}: {kb:6.1f} KB  ({raw_kb / kb:4.0f} x smaller)  average error {error:.2f}")
    results.append(again)

# STEP 3: PNG keeps every pixel exactly (lossless)
ok, png = cv2.imencode(".png", photo)
print(f"PNG       : {len(png) / 1024:6.1f} KB  (no error at all)")

# STEP 4: see the difference: quality 95 next to quality 10, zoomed in on the middle
top, left = photo.shape[0] // 2 - 60, photo.shape[1] // 2 - 60
zoom95 = cv2.resize(results[0][top:top + 120, left:left + 120], (360, 360), interpolation=cv2.INTER_NEAREST)
zoom10 = cv2.resize(results[4][top:top + 120, left:left + 120], (360, 360), interpolation=cv2.INTER_NEAREST)
ev.save(np.hstack([zoom95, zoom10]), "quality_95_vs_10")
