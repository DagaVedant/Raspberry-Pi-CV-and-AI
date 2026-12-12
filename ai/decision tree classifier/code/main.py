"""
Decision Tree Classifier
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: the same examples and the same split as the KNN pose classifier
ev.start("Decision tree")
numbers, labels = ev.load_examples(ev.option("data", "poses"))
train_x, test_x, train_y, test_y = train_test_split(numbers, labels, test_size=0.25, random_state=1, stratify=labels)

# STEP 2: names for the 12 numbers, so the rules are readable
NAMES = []
for point in ["left_wrist", "right_wrist", "left_elbow", "right_elbow", "left_hip", "right_hip"]:
    NAMES.append(point + "_x")
    NAMES.append(point + "_y")

# STEP 3: a small tree: at most 3 questions deep
tree = DecisionTreeClassifier(max_depth=3, random_state=1)
tree.fit(train_x, train_y)
print(f"test score: {tree.score(test_x, test_y) * 100:.1f} % correct")

# STEP 4: print the rules it found
print(export_text(tree, feature_names=NAMES))
