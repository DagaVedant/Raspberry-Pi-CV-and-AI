# Lighting Test

In this mini project I tested how dark and grainy a picture can get before the face finder misses my face.

## How It Works

- It starts with one photo of me.
- It makes copies that are darker and darker.
- It repeats each step with added grain.
- It asks the face finder about every copy and prints a table.

## Result

| Light | Grain | Face found | Score |
|---|---|---|---|
| 100 % | 0 | yes | 0.96 |
| 100 % | 12 | yes | 0.88 |
| 60 % | 0 | yes | 0.96 |
| 60 % | 12 | yes | 0.85 |
| 40 % | 0 | yes | 0.95 |
| 40 % | 12 | yes | 0.85 |
| 25 % | 0 | yes | 0.93 |
| 25 % | 12 | no | 0.00 |
| 15 % | 0 | yes | 0.90 |
| 15 % | 12 | no | 0.00 |
| 10 % | 0 | yes | 0.83 |
| 10 % | 12 | no | 0.00 |
| 6 % | 0 | yes | 0.52 |
| 6 % | 12 | no | 0.00 |

Without grain the face was still found at 6 % light. With grain it was lost at 25 % light and below.

![A very dark and grainy copy of my photo, where my head is barely visible](images/dark_and_grainy.png)

## How to Run

With Python 3.11, from the repo folder:

```bash
pip install -r requirements.txt
python3 "ai/lighting test/code/main.py" --source your_clip.mp4 --test
```
