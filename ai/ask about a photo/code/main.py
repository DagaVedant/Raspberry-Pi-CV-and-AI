"""
Ask About a Photo
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import time

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; is the AI running?
ev.start("Ask the AI")
if not ev.ai_ready():
    print("the local AI is not running: start Ollama first, see the main README")
    raise SystemExit

# STEP 2: one photo, two questions, two models
photo = ev.picture(test="selfie")
questions = ["Describe this photo in one sentence.", "Is the person smiling? Answer yes or no."]
models = ["moondream", "qwen2.5vl:3b"]

# STEP 3: ask every model every question, and time each answer
for question in questions:
    print(f"Q: {question}")
    for model in models:
        t0 = time.time()
        answer = ev.ask_ai(question, photo, model=model)
        seconds = time.time() - t0
        print(f"   {model:13} ({seconds:5.1f} s): {answer}")

# STEP 4: your own question:  --question "What colour is the wall?"
mine = ev.option("question", "")
if mine != "":
    print("A:", ev.ask_ai(mine, photo, model="qwen2.5vl:3b"))
ev.save(photo, "asked_about")
