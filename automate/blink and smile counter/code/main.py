"""
Blink and Smile Counter
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start
ev.start("Blink and smile counter")
blinks, smiles = 0, 0
eyes_closed, smiling = False, False
seen = 0

for frame in ev.frames(test="face"):
    faces = ev.face_details(frame)
    if len(faces) == 0:
        ev.show(frame, "counter")
        continue
    face = faces[0]
    seen = seen + 1

    # STEP 2: a blink STARTS when both eyes go from open to closed (score above 0.5)
    closed_now = face["blink_left"] > 0.5 and face["blink_right"] > 0.5
    if closed_now and not eyes_closed:
        blinks = blinks + 1
    eyes_closed = closed_now

    # STEP 3: the same idea for smiles
    smiling_now = face["smile"] > 0.5
    if smiling_now and not smiling:
        smiles = smiles + 1
    smiling = smiling_now

    # STEP 4: show the scores and the counts
    ev.write(frame, f"blinks {blinks}  smiles {smiles}", 20, 40)
    ev.write(frame, f"eyes {face['blink_left']:.2f} {face['blink_right']:.2f}  smile {face['smile']:.2f}", 20, 80, 0.7)
    ev.show(frame, "counter")

print(f"face seen in {seen} pictures: {blinks} blinks, {smiles} smiles")
