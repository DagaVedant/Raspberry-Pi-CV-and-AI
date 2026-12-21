# Captions and Hashtags

In this mini project I had a local AI write a caption and hashtags for a photo booth picture, and drew them under the photo.

## How It Works

- It takes one photo from the booth.
- It asks the AI for a JSON answer with one short friendly caption and 3 fitting hashtags.
- If the answer is not usable, it falls back to a default caption so the booth never breaks.
- It keeps only plain letters in the caption and adds the # if the AI forgets it.
- It draws the caption and the hashtags in a white band under the photo, shrinking long captions until they fit.

## Result

I used a photo of me smiling. The caption was "Smiling through the window, enjoying the view!" and the hashtags were #windowview #smile #daylight. There is no window; the caption invented it.

![The photo with a white band under it carrying the AI caption and hashtags](images/captioned.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Ollama must also be running with the qwen2.5vl:3b model. Then:

```bash
pip install -r requirements.txt
python3 "ai/captions and hashtags/code/main.py"
```
