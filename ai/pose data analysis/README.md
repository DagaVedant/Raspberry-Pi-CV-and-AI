# Pose Data Analysis

I checked a set of 200 saved poses before training anything on it, and plotted
where the left wrist is in each one.

## How It Works

- Each example is one pose, stored as 12 numbers and a name.
- The program counts how many examples each pose has.
- It averages the left wrist position for each pose.
- It draws one dot per example, with one color per pose.
- If the dots form separate groups, a computer should be able to tell the poses apart.

## Result

![Left wrist position for each pose](images/left_wrist.png)

Superhero, T-pose and heart separate clearly. Dab and victory overlap, so the
left wrist alone is not enough to tell those two apart.

200 examples, 40 for each pose. Distances are in shoulder widths. A negative y
means higher up.

| Pose | Average x | Average y |
|---|---|---|
| Dab | 1.85 | -1.52 |
| Heart | 0.47 | -2.28 |
| Superhero | 0.69 | 1.50 |
| T-pose | 2.27 | -0.03 |
| Victory | 1.48 | -2.20 |

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/pose data analysis/code/main.py" --test
```

The chart is saved to `ai/pose data analysis/images/left_wrist.png`.
