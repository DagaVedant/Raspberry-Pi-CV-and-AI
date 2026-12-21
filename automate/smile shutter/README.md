# Smile Shutter

In this mini project I made a camera that takes a photo by itself when everyone in the picture is smiling.

## How It Works

- The program scores how much every face in each picture is smiling and writes the score under the chin.
- A slider sets how strong the smile must be, and I ran it with the default of 0.5.
- It counts how many pictures in a row every face has been smiling above the limit.
- As soon as that streak reaches 5, it takes a photo; a new photo needs a new streak of 5.
- It also keeps track of the best "smallest smile" it has seen, which is the lowest score among all faces in one picture.

## Result

I ran it on a 53 second recording of me. It took 2 photos, and the best smallest smile in a picture was 0.89, against the 0.5 that was needed.

![My smile scored 0.85, written on the picture near my chin](images/smile.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Then:

```bash
pip install -r requirements.txt
python3 "automate/smile shutter/code/main.py"
```
