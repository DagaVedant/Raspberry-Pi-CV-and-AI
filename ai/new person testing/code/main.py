"""
New Person Testing
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: two students' examples
ev.start("Test on a friend")
me_x, me_y = ev.load_examples("poses")
friend_x, friend_y = ev.load_examples("poses_friend")

# STEP 2: trained on me, tested on me (examples it did not see)
train_x, test_x, train_y, test_y = train_test_split(me_x, me_y, test_size=0.25, random_state=1, stratify=me_y)
model = KNeighborsClassifier(n_neighbors=5).fit(train_x, train_y)
print(f"trained on me,   tested on me     : {model.score(test_x, test_y) * 100:5.1f} %")

# STEP 3: the same model, tested on my friend
print(f"trained on me,   tested on friend : {model.score(friend_x, friend_y) * 100:5.1f} %")

# STEP 4: the fix: train on BOTH of us (half of my friend's examples), test on my friend's other half
f_train_x, f_test_x, f_train_y, f_test_y = train_test_split(friend_x, friend_y, test_size=0.5, random_state=1, stratify=friend_y)
both = KNeighborsClassifier(n_neighbors=5).fit(train_x + f_train_x, train_y + f_train_y)
print(f"trained on both, tested on friend : {both.score(f_test_x, f_test_y) * 100:5.1f} %")
print("lesson: collect examples from many different people before the fair")
