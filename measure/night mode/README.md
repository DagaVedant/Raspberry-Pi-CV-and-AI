# Night Mode

I tried to make a dark room picture look brighter without making it look noisier. I compared a
picture that was just brightened with one where I first averaged several pictures together.

## How It Works

- The program keeps the last 10 pictures in a list and averages them into one picture.
- Averaging cancels out random grain, because grain changes from picture to picture.
- Both the averaged picture and the single latest picture are brightened 3 times.
- The two pictures are shown side by side in the browser.
- The program measures the grain in each picture by comparing it with a smoothed copy of itself.

## Result

![A book and a cup on a desk in a dark room, the left half simply brightened and the right half made with night mode](images/comparison.png)

The camera was held at 100 ms exposure with gain 16. Night mode has less grain than plain
brightening (2.8 against 3.1), so stacking pictures does help a little in the dark.

```
grain, plain brightening: 3.1
grain, night mode:        2.8
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/night mode/code/main.py"
```
