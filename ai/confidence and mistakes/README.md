# Confidence and Mistakes

I built a mini project that tests how the classifier reacts when a photo gets harder. I ran it on one photo of me holding a notebook.

## How It Works

- The program takes one photo and makes four harder versions of it: dark, blurred, upside down and tiny (32 px).
- It asks the same YOLO classifier about each version and keeps the best guess and its confidence.
- It prints a table of each version, the best guess and how sure the model was.
- It makes a small labelled copy of each version with the guess and percentage written on it.
- The five copies are pasted into one sheet.

## Result

Photo used: me holding a notebook. Every guess was wrong, and the most confident one (upside down) was just as wrong:

```
original     seat_belt 12.9 %
dark         laptop 10.5 %
blurred      pick 7.9 %
upside down  chain_mail 56.8 %
tiny (32 px) revolver 8.4 %
```

![The original photo and its four harder versions, each with the model's guess](images/versions.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "ai/confidence and mistakes/code/main.py"
```
