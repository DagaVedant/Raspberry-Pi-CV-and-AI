"""
k-NN Pose Classifier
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

# STEP 1: the examples, split: 75 % to learn from, 25 % to test with (shuffled, the same way every time)
ev.start("k-NN pose classifier")
numbers, labels = ev.load_examples(ev.option("data", "poses"))
train_x, test_x, train_y, test_y = train_test_split(numbers, labels, test_size=0.25, random_state=1, stratify=labels)

# STEP 2: "training" k-NN is just remembering the examples
model = KNeighborsClassifier(n_neighbors=5)
model.fit(train_x, train_y)

# STEP 3: the honest score: on the test examples
score = model.score(test_x, test_y)
print(f"trained on {len(train_y)} examples, tested on {len(test_y)}: {score * 100:.1f} % correct")

# STEP 4: live: name the pose, and react
EFFECTS = {"t_pose": "AIRPLANE MODE", "victory": "WINNER!", "heart": "LOVE IT!", "superhero": "HERO SHOT", "dab": "DAB!"}
seen = {}
for frame in ev.frames(test="pose"):
    body = ev.find_pose(frame)
    if body is not None:
        pose = model.predict([ev.pose_numbers(body)])[0]
        votes = model.predict_proba([ev.pose_numbers(body)])[0].max()
        seen[str(pose)] = seen.get(str(pose), 0) + 1
        ev.write(frame, f"{EFFECTS[pose]}  ({votes * 100:.0f} % of votes)", 20, 50, 1.0, (0, 220, 255))
    ev.show(frame, "poses")
print("live predictions:", seen)
ev.save(frame, "knn_live")
