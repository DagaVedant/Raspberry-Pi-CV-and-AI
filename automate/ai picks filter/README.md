# AI Picks the Filter

In this mini project I asked a local AI model to look at a photo and decide which filter and brightness it should get.

## How It Works

- The AI may choose between five filters: none, warm, cool, vintage, and black and white.
- It asks the model for a JSON answer with the filter, a brightness number from -60 to 60, and a short reason.
- It checks the answer: an unknown filter or a bad number falls back to a safe default.
- A second check is a simple measurement: if the photo is measured dark but the AI did not brighten it, it uses +40 instead.
- It applies the brightness change and the chosen filter, then saves the original and the result side by side.

## Result

I used a picture of me from a recording. The AI said filter none and brightness 0, with the reason that the photo is well-balanced with no noticeable overexposure or underexposure. The average brightness stayed at 112 before and after. The photo looks dim to me, so I do not fully agree with the AI.

![The original photo and the AI-processed one side by side; the AI chose no filter and no brightness change](images/ai_filter.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Ollama must also be running with the qwen2.5vl:3b model. Then:

```bash
pip install -r requirements.txt
python3 "automate/ai picks filter/code/main.py"
```
