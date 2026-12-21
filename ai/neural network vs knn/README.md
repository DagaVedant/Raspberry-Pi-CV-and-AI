# Neural Network vs KNN

I compared a small neural network with k-NN on a harder saved set of pose examples, and showed what happens when a big network gets too few examples.

## How It Works

- The program loads the saved pose examples and splits them into a practice set and a test set.
- The small neural network has one hidden layer of 32 units and practises for up to 600 rounds.
- k-NN classifies a new pose by the votes of its 5 closest saved examples.
- To show overfitting, a big network practises on only 3 examples of each pose, then takes the same test.
- The program plots the loss (how wrong) after every practice round and saves the chart.

## Result

![Loss after every practice round: the mistakes shrink as the network practises](images/loss_curve.png)

The small network and k-NN both score well on examples they did not practise on. The big net was 100 % right on its 15 examples but only 73.8 % on the test set: it memorized them instead of learning.

| Model | Train | Test |
|---|---|---|
| Neural net (32 hidden units, 600 rounds) | 99.2 % | 95.0 % |
| k-NN (5 neighbors) | 97.5 % | 93.8 % |
| Big net on 15 examples | 100.0 % | 73.8 % |

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/neural network vs knn/code/main.py" --test
```

The chart is saved to `ai/neural network vs knn/images/loss_curve.png`.
