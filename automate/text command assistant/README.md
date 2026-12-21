# Text Command Assistant

In this mini project I had a local AI run the photo booth for me: I say what I want in plain words, and it picks the right booth functions.

## How It Works

- I give the AI three tools: set the background, set a colour filter, and take a photo.
- Each tool is a plain Python function that changes the booth settings, and the AI only calls tools we know.
- It sends one request to the AI, which answers with the tool calls it wants.
- The program runs those calls, one after another, and prints what each one did.

## Result

I ran three built-in requests with the qwen2.5:3b model on the Pi in Ollama. The second request did not ask for a photo, but the AI took one anyway. The tools only change the booth settings; the saved picture itself is not altered.

```
YOU : Put me on the beach and take a photo
BOOTH: background is now beach
BOOTH: photo taken
YOU : Make it look old-fashioned
BOOTH: filter is now vintage
BOOTH: photo taken
YOU : Space background please, then snap it
BOOTH: background is now space
BOOTH: photo taken
booth now: {'background': 'space', 'filter': 'vintage', 'photos': 3}
```

The background and filter choices matched all three requests.

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Ollama must also be running with the qwen2.5:3b model. Then:

```bash
pip install -r requirements.txt
python3 "automate/text command assistant/code/main.py"
```
