# Countdown Capture

I made a photo booth button that counts down 3 seconds before it takes a photo. When the
countdown ends, the photo is saved and the screen flashes white.

## How It Works

- The program shows the live camera picture with a "take photo" button.
- When I press the button, the program starts counting down from 3.
- Every second, a big number (3, 2 or 1) is written on the screen.
- The program keeps a copy of the picture with nothing written on it, so the number does not
  end up in the photo.
- When the time is up, the program saves the clean photo, flashes the screen white and goes
  back to waiting for the next press.

## Result

![The live view during the countdown, with a large number 3 over the book and the cup](images/counting.jpg)

![The saved photo of the book and the cup, with no number on it](images/photo.png)

I pressed the button once and the program took 1 photo of the book and the cup on the desk.
It saved the photo without the countdown number on it.

```
photos taken: 1
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "filters/countdown capture/code/main.py"
```
