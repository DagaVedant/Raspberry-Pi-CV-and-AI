"""
Auto-Framing
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; where the "virtual camera" looks now (centre x, centre y, zoom)
ev.start("Auto-framing")
look_x, look_y, zoom = 320.0, 240.0, 1.0
found = 0

for frame in ev.frames(test="booth"):
    h, w = frame.shape[0], frame.shape[1]

    # STEP 2: find faces; aim at the first one, zoomed so the face fills about a third of the height
    faces = ev.find_faces(frame)
    if len(faces) > 0:
        found = found + 1
        face = faces[0]
        target_x = face["x"] + face["w"] / 2
        target_y = face["y"] + face["h"] / 2
        target_zoom = min(2.5, max(1.0, h / (3 * face["h"])))
    else:
        target_x, target_y, target_zoom = w / 2, h / 2, 1.0      # nobody: zoom back out

    # STEP 3: move only 10 % of the way each picture: smooth, not jumpy
    look_x = look_x + 0.1 * (target_x - look_x)
    look_y = look_y + 0.1 * (target_y - look_y)
    zoom = zoom + 0.1 * (target_zoom - zoom)

    # STEP 4: cut out the area around (look_x, look_y), kept inside the picture, and blow it up
    cw, ch = int(w / zoom), int(h / zoom)
    left = int(min(max(look_x - cw / 2, 0), w - cw))
    top = int(min(max(look_y - ch / 2, 0), h - ch))
    view = cv2.resize(frame[top:top + ch, left:left + cw], (w, h))
    ev.show(view, "auto-framing")

print(f"face found in {found} pictures; zoom {zoom:.2f}, looking at ({look_x:.0f}, {look_y:.0f})")
ev.save(view, "auto_frame")
