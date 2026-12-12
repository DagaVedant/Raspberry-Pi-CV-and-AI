"""
Pose Data Analysis
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
import matplotlib
matplotlib.use("Agg")                     # draw into a file, not a window (the Pi has no screen)
import matplotlib.pyplot as plt  # noqa: E402

import camera_utils as ev  # noqa: E402
ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)


# STEP 1: load the examples: a list of number-lists, and a list of labels
ev.start("Look at the data")
numbers, labels = ev.load_examples(ev.option("data", "poses"))
print("examples:", len(labels), "  numbers in each:", len(numbers[0]))

# STEP 2: count each label
for name in sorted(set(labels)):
    print(f"  {name:10} {labels.count(name)} examples")

# STEP 3: the average left-wrist position (numbers 0 and 1) for each pose
for name in sorted(set(labels)):
    xs, ys = [], []
    for k in range(len(labels)):
        if labels[k] == name:
            xs.append(numbers[k][0])
            ys.append(numbers[k][1])
    print(f"  {name:10} left wrist on average at x {sum(xs) / len(xs):5.2f}, y {sum(ys) / len(ys):5.2f} shoulder-widths")
    # STEP 4: one coloured dot per example
    plt.scatter(xs, ys, label=name, s=18)

plt.gca().invert_yaxis()                  # y grows downwards in pictures: show "up" as up
plt.xlabel("left wrist x (shoulder-widths)")
plt.ylabel("left wrist y (shoulder-widths)")
plt.legend()
plt.title("Each dot is one example")
plt.savefig("images/left_wrist.png", dpi=120)
ev.save(cv2.imread("images/left_wrist.png"), "left_wrist")
print("picture saved: images/left_wrist.png")
