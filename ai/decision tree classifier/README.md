# Decision Tree Classifier

I trained a small decision tree on the saved pose data and printed the rules it
used to tell the poses apart.

## How It Works

- Each example is one pose, stored as 12 numbers and a pose name.
- The program reads the examples from `testmedia/poses.csv`.
- It uses three out of four examples for training and keeps one out of four for testing.
- A decision tree asks yes or no questions about the numbers, like "is the right wrist above a certain height?".
- The tree is allowed at most three questions deep, so it stays small and easy to read.
- It prints how often the tree is correct on the test examples, and then the full list of rules.

## Result

```text
test score: 98.0 % correct
|--- right_wrist_y <= -1.38
|   |--- left_wrist_x <= 1.16
|   |   |--- right_wrist_x <= -1.64
|   |   |   |--- class: victory
|   |   |--- right_wrist_x >  -1.64
|   |   |   |--- class: heart
|   |--- left_wrist_x >  1.16
|   |   |--- right_wrist_x <= -0.58
|   |   |   |--- class: victory
|   |   |--- right_wrist_x >  -0.58
|   |   |   |--- class: heart
|--- right_wrist_y >  -1.38
|   |--- right_wrist_x <= -1.58
|   |   |--- class: t_pose
|   |--- right_wrist_x >  -1.58
|   |   |--- left_wrist_y <= 0.02
|   |   |   |--- class: dab
|   |   |--- left_wrist_y >  0.02
|   |   |   |--- class: superhero
```

The tree is correct on 98.0 % of the test examples. With only three questions
deep, it uses the wrist positions to sort all five poses, which shows that the
poses differ enough for a computer to separate them.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/decision tree classifier/code/main.py" --test
```
