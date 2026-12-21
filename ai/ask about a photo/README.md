# Ask About a Photo

In this mini project I sent one photo of myself to two local AI models and asked them about it.

## How It Works

- It first checks that the local AI is running, and exits with a hint if it is not.
- It takes one photo of me holding a notebook.
- It asks two built-in questions: describe the photo in one sentence, and whether the person is smiling.
- Every model (moondream and qwen2.5vl:3b) answers every question, and the program times each answer.
- With the --question option I can ask my own question, which goes to qwen2.5vl:3b.

## Result

Both models run on the Pi with Ollama in Docker. For "Describe this photo in one sentence", moondream took 56.5 s and gave a garbled answer that misread the notebook title, while qwen2.5vl:3b took 259.4 s and said: A person is holding a notebook with the title PSAT & SAT Prep on it. For "Is the person smiling?", moondream gave an empty answer in 1.1 s and qwen2.5vl:3b answered No in 1.5 s. On my own question, What is written on the notebook?, qwen2.5vl:3b read PSAT & SAT Prep correctly but got the name on it wrong.

![Me holding a notebook, the photo both models were asked about](images/asked_about.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. Ollama must also be running with the moondream and qwen2.5vl:3b models. Then:

```bash
pip install -r requirements.txt
python3 "ai/ask about a photo/code/main.py"
```
