"""
AI Picks the Filter
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2
import numpy as np

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the filters the AI may choose from
ev.start("The AI picks the filter")
FILTERS = ["none", "warm", "cool", "vintage", "black and white"]
photo = ev.picture(test="dark")

# STEP 2: ask for a decision in JSON
question = ('You edit photo booth pictures. Look at this photo: is it too dark, too bright, or fine? Reply with JSON '
            'with three keys: "filter" (one of: none, warm, cool, vintage, black and white), "brightness" (a whole '
            'number from -60 to 60: positive makes it brighter), and "reason" (a few words).')
reply = ev.ask_ai(question, photo, model="qwen2.5vl:3b", want_json=True)
print("the AI said:", reply)

# STEP 3: check the answer: a filter from our list, a number in range. Otherwise: safe defaults
choice, brightness = "none", 0
if reply is not None:
    if reply.get("filter") in FILTERS:
        choice = reply["filter"]
    try:
        brightness = int(max(-60, min(60, float(reply.get("brightness", 0)))))
    except (TypeError, ValueError):
        brightness = 0
# a second opinion from a measurement: a dark photo (average below 80) must not get darker or stay the same
if photo.mean() < 80 and brightness <= 0:
    print(f"check: the photo is dark (average {photo.mean():.0f}) but the AI chose {brightness}: using +40 instead")
    brightness = 40
print(f"using: filter {choice}, brightness {brightness:+d}")

# STEP 4: apply it
out = cv2.convertScaleAbs(photo, alpha=1.0, beta=brightness)
if choice == "warm":
    out = cv2.add(out, (0, 15, 40, 0))
elif choice == "cool":
    out = cv2.add(out, (40, 10, 0, 0))
elif choice == "black and white":
    out = cv2.cvtColor(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
elif choice == "vintage":
    out = cv2.transform(out, np.array([[0.131, 0.534, 0.272], [0.168, 0.686, 0.349], [0.189, 0.769, 0.393]]))
print(f"average brightness: before {photo.mean():.0f}, after {out.mean():.0f}")
ev.save(np.hstack([photo, out]), "ai_filter")
