# Pose Data Collection

In this mini project I made a program that saves labelled examples of body poses for training.

## How It Works

- It knows five pose names.
- It finds the body points in each picture.
- It turns the points into 12 numbers that do not depend on where the person stands.
- A button saves the numbers together with the pose name.
- At the end it counts the examples of each pose.

## Result

I ran it in test mode on the pictures that came with the project, so the poses are not mine.

```
examples collected: {'t_pose': 1, 'victory': 0, 'heart': 1, 'superhero': 0, 'dab': 1}
```

The three saved examples have nearly the same numbers, so their labels do not describe three different poses. This run only shows that saving works.

## How to Run

With Python 3.11, from the repo folder:

```bash
pip install -r requirements.txt
python3 "ai/pose data collection/code/main.py" --source your_clip.mp4 --test
```
