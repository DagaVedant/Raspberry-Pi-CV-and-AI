"""
Reliability Testing
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import random

sys.path.insert(0, os.path.join(PROJECT, "projects", "photo_booth"))
import brain  # noqa: E402

import camera_utils as ev  # noqa: E402
ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)


# STEP 1: start; random but repeatable (the same "random" visits every time)
ev.start("Test 100 visits")
random.seed(26)
problems, photos = 0, 0

for visit in range(100):
    state, since, last_photo, counting_since, last_seen = "IDLE", 0, -10, None, 0
    # STEP 2: one visit: 40 to 90 seconds of random events, then 30 seconds with nobody there
    length = random.randint(40, 90)
    for second in range(length + 30):
        here = second < length and random.random() < 0.9
        gesture = "none"
        if here:
            gesture = random.choice(["none"] * 8 + ["thumbs_up", "victory"])
        if here:
            last_seen = second
        sensed = {"motion": here and random.random() < 0.5, "person": here, "gesture": gesture,
                  "button": here and random.random() < 0.03, "nobody_for": second - last_seen}
        new_state, action = brain.next_state(state, second - since, sensed)

        # STEP 3: check the rules
        if action == "start countdown":
            counting_since = second
        if action == "take photo":
            photos = photos + 1
            if counting_since is None or second - counting_since < brain.COUNTDOWN_SECONDS:
                problems = problems + 1
                print(f"visit {visit}: photo without a full countdown at second {second}")
            if second == last_photo:
                problems = problems + 1
            last_photo, counting_since = second, None
        if new_state != state:
            state, since = new_state, second
    if state != "IDLE":
        problems = problems + 1
        print(f"visit {visit}: still in {state} after everybody left")

# STEP 4: the report
print(f"100 visits, {photos} photos, {problems} problems")
