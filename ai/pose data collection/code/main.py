"""
Pose Data Collection
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the five poses
ev.start("Collect poses")
POSES = ["t_pose", "victory", "heart", "superhero", "dab"]
counts = {}
for p in POSES:
    counts[p] = 0


# STEP 2: the recipe: pose points -> 12 numbers (the same as ev.pose_numbers)
def pose_numbers(body):
    cx = (body["left_shoulder"][0] + body["right_shoulder"][0]) / 2         # middle of the shoulders
    cy = (body["left_shoulder"][1] + body["right_shoulder"][1]) / 2
    width = max(abs(body["left_shoulder"][0] - body["right_shoulder"][0]), 1)
    numbers = []
    for name in ["left_wrist", "right_wrist", "left_elbow", "right_elbow", "left_hip", "right_hip"]:
        numbers.append(round((body[name][0] - cx) / width, 3))
        numbers.append(round((body[name][1] - cy) / width, 3))
    return numbers


for frame in ev.frames(test="pose"):
    label = ev.choice("pose name", POSES)
    body = ev.find_pose(frame)

    # STEP 3: the button saves one example: the label and the 12 numbers
    if body is not None and ev.button("save example"):
        numbers = pose_numbers(body)
        ev.save_example("my_poses", label, numbers)
        counts[label] = counts[label] + 1
        print(f"saved '{label}': {numbers[:4]} ...")
    ev.write(frame, f"{label}: {counts[label]} examples", 20, 40)
    ev.show(frame, "collect")

# STEP 4: how many of each?
print("examples collected:", counts)
