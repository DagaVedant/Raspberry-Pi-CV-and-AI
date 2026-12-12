"""
Gesture Shutter
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the filters to cycle through, and counters
ev.start("Gesture shutter")
FILTERS = ["none", "grey", "warm", "cool"]
current = 0
held_name, held_for = "none", 0
photos = 0

for frame in ev.frames(test="hands", loop=False):
    # STEP 2: the gesture now, and for how many pictures in a row
    name, sure = ev.gesture(frame)
    if name == held_name:
        held_for = held_for + 1
    else:
        held_name, held_for = name, 1

    # STEP 3: act once, exactly when a gesture has been held for 8 pictures
    if held_for == 8 and name == "thumbs_up":
        photos = photos + 1
        ev.save_photo(frame, "gesture")
        print(f"thumbs up -> photo {photos}")
    if held_for == 8 and name == "victory":
        current = (current + 1) % len(FILTERS)
        print("victory -> filter:", FILTERS[current])

    # STEP 4: apply the current filter
    if FILTERS[current] == "grey":
        frame = cv2.cvtColor(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    elif FILTERS[current] == "warm":
        frame = cv2.add(frame, (0, 15, 40, 0))
    elif FILTERS[current] == "cool":
        frame = cv2.add(frame, (40, 10, 0, 0))
    ev.write(frame, f"{name} {sure:.2f}  filter: {FILTERS[current]}", 15, 35, 0.8)
    ev.show(frame, "gestures")

print(f"photos taken: {photos}; filter now: {FILTERS[current]}")
ev.save(frame, "gesture_shutter")
