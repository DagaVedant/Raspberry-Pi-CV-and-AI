# New Person Testing

I trained a small pose classifier on one set of saved pose examples and tested
it on a second, different set. Then I trained on both sets together to see if
the score came back up.

## How It Works

- There are two sets of saved examples, "me" and "friend", with 200 poses each.
- A simple model learns from examples by comparing them to the ones it already knows.
- First I split my own examples: it trains on most of them and is tested on the rest it did not see.
- Then the same model is tested on the friend's examples without any new training.
- Finally it trains on the same part of my examples plus half of the friend's, and is tested on the friend's other half.

## Result

```
trained on me,   tested on me     : 100.0 %
trained on me,   tested on friend :  69.0 %
trained on both, tested on friend :  95.0 %
```

The 100 % is on examples from the same person, which is the easy case. On a
different person the score drops to 69 %, and training on both people's
examples together brings it back up to 95 %.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/new person testing/code/main.py" --test
```
