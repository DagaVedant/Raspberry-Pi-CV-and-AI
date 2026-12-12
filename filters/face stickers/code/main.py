"""
Face Stickers
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import math

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start
ev.start("Face stickers")
stickers_placed = 0
eye_gap = 0.0

for frame in ev.frames(test="booth"):
    look = ev.choice("sticker", ["sunglasses", "party hat", "crown", "everything"])

    for face in ev.find_faces(frame):
        # STEP 2: the two eyes -> their middle point and the distance between them
        rx, ry = face["right_eye"]
        lx, ly = face["left_eye"]
        middle_x, middle_y = (rx + lx) / 2, (ry + ly) / 2
        eye_gap = math.hypot(lx - rx, ly - ry)

        # STEP 3: place the stickers relative to the face
        if look in ["sunglasses", "everything"]:
            ev.sticker(frame, "sunglasses", middle_x, middle_y, eye_gap * 2.4)
        if look in ["party hat", "everything"]:
            ev.sticker(frame, "party_hat", middle_x, face["y"] - face["h"] * 0.55, face["w"] * 0.65)
        if look == "crown":
            ev.sticker(frame, "crown", middle_x, face["y"] - face["h"] * 0.15, face["w"] * 1.1)
        stickers_placed = stickers_placed + 1
    ev.show(frame, "stickers")
    if look == "everything":
        ev.save(frame, "face_stickers")

# STEP 4: report
print(f"stickers placed in {stickers_placed} pictures; eyes {eye_gap:.0f} pixels apart")
