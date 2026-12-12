"""
Smile Shutter
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start
ev.start("Smile shutter")
smiling_for = 0
photos = 0
best = 0.0

for frame in ev.frames(test="face"):
    limit = ev.slider("smile needed", 0.5, 0.05, 0.95)

    # STEP 2: every face's smile score
    faces = ev.face_details(frame)
    scores = []
    for face in faces:
        scores.append(face["smile"])
        x, y = face["points"]["chin"]
        ev.write(frame, f"smile {face['smile']:.2f}", x - 60, y + 30, 0.7)

    # STEP 3: all faces smiling? (and at least one face)
    if len(scores) > 0 and min(scores) >= limit:
        smiling_for = smiling_for + 1
    else:
        smiling_for = 0
    if len(scores) > 0:
        best = max(best, min(scores))

    # STEP 4: 5 pictures in a row of smiles -> photo
    if smiling_for == 5:
        photos = photos + 1
        ev.save_photo(frame, "smile")
        print(f"everyone smiled -> photo {photos}")
    ev.write(frame, f"faces {len(faces)}  smiling for {smiling_for}", 20, 40, 0.8)
    ev.show(frame, "smile shutter")

print(f"photos: {photos}; the best 'smallest smile' in a picture: {best:.2f} (needed {limit})")
ev.save(frame, "smile_shutter")
