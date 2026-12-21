# Learned Style

I trained a small model on example edits, so the program can guess the brightness,
contrast and saturation settings that suit a new live picture.

## How It Works

- Three numbers describe a scene: the average grey level, the spread of grey levels and the average colourfulness.
- An example file that came with the project holds 60 scenes, each labelled with brightness, contrast and saturation.
- A K-nearest-neighbours model with 5 neighbours finds the examples most like the current scene and averages their settings.
- The predicted settings are applied to the live picture in the same way as manual adjustment.
- A save button lets me keep or correct the suggested settings, and new examples are stored for later.

## Result

![A book and a cup on a desk, before on the left and after the settings the model predicted on the right](images/before-after.png)

The model learned from the 60 examples that came with the project. For the live dark scene
it guessed brightness +64, contrast 1.34 and saturation 0.92 from the scene numbers
17.6, 22.6 and 117.3. The result is brighter but looks washed out.

```
learned from 60 examples
scene [17.6, 22.6, 117.3] -> brightness +64, contrast 1.34, saturation 0.92
```

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "automate/learned style/code/main.py"
```
