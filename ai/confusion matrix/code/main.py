"""
Confusion Matrix
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: train exactly as in the KNN pose classifier, but with very noisy test examples to make mistakes visible
ev.start("Confusion matrix")
numbers, labels = ev.load_examples(ev.option("data", "poses_friend"))
train_x, test_x, train_y, test_y = train_test_split(numbers, labels, test_size=0.5, random_state=3, stratify=labels)
model = KNeighborsClassifier(n_neighbors=5).fit(train_x, train_y)
said = model.predict(test_x)

# STEP 2: the matrix: rows = true pose, columns = predicted pose
names = sorted(set(labels))
matrix = confusion_matrix(test_y, said, labels=names)

# STEP 3: print it as a table
header = " " * 12
for n in names:
    header = header + f"{n:>11}"
print(header + "   <- the model said")
for i in range(len(names)):
    row = f"{names[i]:>12}"
    for j in range(len(names)):
        row = row + f"{matrix[i][j]:>11}"
    print(row)

# STEP 4: per pose: how many of its test examples were named correctly
for i in range(len(names)):
    right = matrix[i][i]
    total = sum(matrix[i])
    print(f"{names[i]:>12}: {right} of {total} right ({100 * right / total:.0f} %)")
