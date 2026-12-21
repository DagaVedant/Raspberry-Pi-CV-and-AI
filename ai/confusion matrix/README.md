# Confusion Matrix

I trained a KNN pose classifier on a noisier second set of saved example data
and made a table of which poses it got right and which ones it mixed up.

## How It Works

- Each example is one pose, stored as 12 numbers and a pose name.
- The program reads a second set of saved example data from `testmedia/poses_friend.csv`. These examples are noisier, which makes the mistakes visible.
- It uses half of the examples for training and keeps the other half for testing.
- A KNN classifier names a test example after the 5 closest training examples.
- The matrix has one row and one column per pose: rows are the true pose, columns are what the model said.
- It also prints how many test examples of each pose were named correctly.

## Result

```text
                    dab      heart  superhero     t_pose    victory   <- the model said
         dab         20          0          0          0          0
       heart          0         18          0          0          2
   superhero          0          0         20          0          0
      t_pose          0          0          0         20          0
     victory          0          3          0          0         17
```

| Pose | Correct | Percent |
|---|---|---|
| dab | 20 of 20 | 100 % |
| heart | 18 of 20 | 90 % |
| superhero | 20 of 20 | 100 % |
| t_pose | 20 of 20 | 100 % |
| victory | 17 of 20 | 85 % |

Four poses were named correctly every time. The only mistakes were heart and
victory confusing each other: 2 hearts were called victory and 3 victories were
called heart.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/confusion matrix/code/main.py" --test
```
