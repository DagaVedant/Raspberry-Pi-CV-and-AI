# What Is It

I built a mini project that asks a small neural network what each picture shows. I ran it on a recording of me holding things.

## How It Works

- The program loads a YOLO image classifier model, about 6 MB the first time it is downloaded.
- For every frame it asks the model what is in the picture.
- It reads the model's 5 best guesses, each with a probability from 0 (no idea) to 1 (certain).
- The guesses and their percentages are written on the picture as a list.
- At the end it prints the 5 best guesses for the last frame.

## Result

Run on a recording of me holding things. It was often wrong or unsure:

```
phone: cellular_telephone 38 % (right)
cup: cellular_telephone 16 % (wrong)
notebook: chain_mail 10 % (wrong)
```

![The what-is-it window classifying a frame of me holding my phone](images/phone.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "ai/what is it/code/main.py"
```
