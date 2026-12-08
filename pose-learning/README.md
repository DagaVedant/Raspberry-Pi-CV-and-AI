# Pose Learning on a Raspberry Pi

These mini projects teach a Raspberry Pi to recognize body poses and pictures.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [Pose Data Analysis](pose-data-analysis) | Counts the examples and plots where the left wrist is. |
| [Decision Tree Classifier](decision-tree-classifier) | Learns yes/no rules that can be read. |
| [Confusion Matrix](confusion-matrix) | Shows which poses get mixed up. |
| [New Person Testing](new-person-testing) | Trains on one person and tests on another. |
| [Neural Network vs KNN](neural-network-vs-knn) | Compares a small neural network with KNN. |
| [Air Digit Recognition](air-digit-recognition) | Reads a digit drawn in the air. |
| [Pose Data Collection](pose-data-collection) | Saves labelled pose examples. |
| [k-NN Pose Classifier](knn-pose-classifier) | Names a pose by comparing it with examples. |
| [Lighting Test](lighting-test) | Finds when the face finder gives up. |

## Highlights

![Left wrist position for each pose](pose-data-analysis/images/left_wrist.png)

![The network's mistakes shrinking with practice](neural-network-vs-knn/images/loss_curve.png)

## Running Them

Each mini project has its own run command in its README. I ran all of these on a
Raspberry Pi 5 inside Docker with Python 3.11. The `pip` steps have not been
tried on their own yet.
