# k-NN Pose Classifier

In this mini project I made a program that names a body pose by comparing it with saved examples.

## How It Works

- It keeps 75 % of the examples to learn from and 25 % to test with.
- Training k-NN is just remembering the examples.
- A new pose is named by a vote of the most similar examples.
- It writes the winning pose and its share of the votes on the picture.

## Result

I ran it with the example data and picture that came with the project.

```
trained on 150 examples, tested on 50: 100.0 % correct
live predictions: {'t_pose': 90}
```

It named the T pose in all 90 pictures.

## How to Run

With Python 3.11, from the repo folder:

```bash
pip install -r requirements.txt
python3 "ai/knn pose classifier/code/main.py" --source your_clip.mp4 --test
```
