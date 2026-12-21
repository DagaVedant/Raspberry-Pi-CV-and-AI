# Reliability Testing

I ran 100 random but repeatable visits through the photo booth and checked
that it never broke its rules.

## How It Works

- Each visit is random seconds of a person arriving, moving, showing a
  gesture or pressing a button.
- A fixed seed makes the same 100 visits run every time.
- After the random part, 30 seconds pass with nobody there.
- The test checks that every photo happens only after a full countdown and
  that two photos never land in the same second.
- It also checks that the booth returns to IDLE after everybody leaves.

## Result

```
100 visits, 356 photos, 0 problems
```

All 100 visits followed the rules. The booth took 356 photos and never broke
a rule in any visit.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "booth/reliability testing/code/main.py" --test
```
