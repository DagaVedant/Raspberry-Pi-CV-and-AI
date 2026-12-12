"""
Booth State Logic
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root

sys.path.insert(0, os.path.join(PROJECT, "projects", "photo_booth"))
import brain  # noqa: E402

import camera_utils as ev  # noqa: E402
ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)


# STEP 1: start; a made-up visit, one line per second: (moving?, person?, gesture, button?)
ev.start("Booth walkthrough")
visit = [(False, False, "none", False)] * 2 + [(True, True, "none", False)] * 3 + \
        [(False, True, "thumbs_up", False)] + [(False, True, "none", False)] * 12 + [(False, False, "none", False)] * 22

# STEP 2: run the brain once per second
state, since, photos, last_seen = "IDLE", 0, 0, 0
for second in range(len(visit)):
    moving, person, gesture, button = visit[second]
    if person:
        last_seen = second
    sensed = {"motion": moving, "person": person, "gesture": gesture, "button": button, "nobody_for": second - last_seen}
    new_state, action = brain.next_state(state, second - since, sensed)

    # STEP 3: print only the moments when something changes
    if action == "take photo":
        photos = photos + 1
    if new_state != state or action != "":
        print(f"second {second:2}: senses {sensed}")
        print(f"           {state} -> {new_state}   {action}")
        state, since = new_state, second

# STEP 4: the visit, in one line
print(f"visit over after {len(visit)} seconds: {photos} photo, booth back in {state}")
