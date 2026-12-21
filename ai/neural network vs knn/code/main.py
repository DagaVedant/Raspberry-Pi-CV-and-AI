"""
Neural Network vs KNN
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from sklearn.model_selection import train_test_split  # noqa: E402
from sklearn.neighbors import KNeighborsClassifier  # noqa: E402
from sklearn.neural_network import MLPClassifier  # noqa: E402

import camera_utils as ev  # noqa: E402
ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)


# STEP 1: the friend's (harder) examples, split in two
ev.start("MLP vs k-NN")
numbers, labels = ev.load_examples("poses_friend")
train_x, test_x, train_y, test_y = train_test_split(numbers, labels, test_size=0.4, random_state=4, stratify=labels)

# STEP 2: the network: one hidden layer of 32 spotters; it practises up to 600 rounds
net = MLPClassifier(hidden_layer_sizes=(32,), max_iter=600, random_state=1)
net.fit(train_x, train_y)
knn = KNeighborsClassifier(n_neighbors=5).fit(train_x, train_y)
print(f"MLP : train {net.score(train_x, train_y) * 100:5.1f} %   test {net.score(test_x, test_y) * 100:5.1f} %   ({net.n_iter_} rounds)")
print(f"k-NN: train {knn.score(train_x, train_y) * 100:5.1f} %   test {knn.score(test_x, test_y) * 100:5.1f} %")

# STEP 3: overfitting: only 3 examples of each pose, and a huge network
few_x, few_y = [], []
for name in sorted(set(labels)):
    for k in range(len(train_y)):
        if train_y[k] == name and few_y.count(name) < 3:
            few_x.append(train_x[k])
            few_y.append(name)
big = MLPClassifier(hidden_layer_sizes=(256, 256), max_iter=2000, random_state=1).fit(few_x, few_y)
print(f"big net, {len(few_y)} examples: train {big.score(few_x, few_y) * 100:5.1f} %   test {big.score(test_x, test_y) * 100:5.1f} %  <- overfitting")

# STEP 4: the learning curve: the loss (how wrong) after every practice round
plt.plot(net.loss_curve_)
plt.xlabel("practice round")
plt.ylabel("loss (how wrong)")
plt.title("The network's mistakes shrink as it practises")
plt.savefig("images/loss_curve.png", dpi=120)
ev.save(cv2.imread("images/loss_curve.png"), "loss_curve")
