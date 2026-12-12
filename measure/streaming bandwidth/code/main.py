"""
Streaming Bandwidth
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: one picture is enough to measure
ev.start("Streaming bandwidth")
frame = ev.picture(test="selfie")
print("size        quality  KB per picture   Mbit/s at 15 fps   Mbit/s at 30 fps")

# STEP 2: try three sizes and three JPEG qualities
for width in [320, 640, 1280]:
    picture = cv2.resize(frame, (width, width * 3 // 4))
    for quality in [90, 70, 40]:
        ok, jpg = cv2.imencode(".jpg", picture, [cv2.IMWRITE_JPEG_QUALITY, quality])
        kb = len(jpg) / 1024

        # STEP 3: 1 byte = 8 bits; 1 megabit = 1 000 000 bits
        mbit_15 = len(jpg) * 8 * 15 / 1000000
        mbit_30 = len(jpg) * 8 * 30 / 1000000
        print(f"{width:4} x {width * 3 // 4:<4}  {quality:4}    {kb:8.1f}       {mbit_15:10.2f}        {mbit_30:10.2f}")

# STEP 4: compare with your Wi-Fi (a school network gives each device maybe 5 to 20 Mbit/s)
print("tip: 640 x 480 at quality 70 is a good booth preview; save the photo itself at full size")
