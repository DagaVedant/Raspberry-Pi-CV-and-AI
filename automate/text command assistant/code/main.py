"""
Text Command Assistant
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the booth's state, and the photo it works on
ev.start("Text command assistant")
photo = ev.picture(test="green_screen")
booth = {"background": "none", "filter": "none", "photos": 0}


# STEP 2: the tools: plain Python functions
def set_background(name):
    if name in ["beach", "space", "city", "none"]:
        booth["background"] = name
        return f"background is now {name}"
    return f"sorry, there is no {name} background"


def set_filter(name):
    if name in ["none", "grey", "warm", "cool", "vintage"]:
        booth["filter"] = name
        return f"filter is now {name}"
    return f"sorry, there is no {name} filter"


def take_photo():
    booth["photos"] = booth["photos"] + 1
    ev.save_photo(photo, "assistant")
    return "photo taken"


# STEP 3: describe the tools to the AI: a name, what it does, and its inputs
TOOLS = [{"name": "set_background", "description": "Change the background behind the person",
          "inputs": {"name": "beach, space, city or none"}},
         {"name": "set_filter", "description": "Change the colour filter", "inputs": {"name": "none, grey, warm, cool or vintage"}},
         {"name": "take_photo", "description": "Take the photo now", "inputs": {}}]

# STEP 4: each request -> the AI's tool calls -> we run them (only tools we know!)
requests = ["Put me on the beach and take a photo", "Make it look old-fashioned", "Space background please, then snap it"]
if not ev.is_test():
    requests = [input("What should the booth do? ")]
for request in requests:
    print("YOU :", request)
    for name, inputs in ev.ask_ai_tools(request, TOOLS):
        if name == "set_background":
            print("BOOTH:", set_background(inputs.get("name", "")))
        elif name == "set_filter":
            print("BOOTH:", set_filter(inputs.get("name", "")))
        elif name == "take_photo":
            print("BOOTH:", take_photo())
print("booth now:", booth)
os.makedirs("data", exist_ok=True)
cv2.imwrite("data/assistant_last.jpg", photo)
