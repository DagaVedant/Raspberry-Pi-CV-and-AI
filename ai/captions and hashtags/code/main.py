"""
Captions and Hashtags
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import cv2

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; a photo from the booth
ev.start("Captions and hashtags")
photo = ev.picture(test="selfie")

# STEP 2: ask for JSON with exactly the parts we want
question = ('Write a caption for this photo booth picture. Reply with JSON with two keys: "caption" (one short, '
            'friendly sentence about what you see in THIS photo) and "hashtags" (a list of 3 fitting hashtags).')
reply = ev.ask_ai(question, photo, model="qwen2.5vl:3b", want_json=True)

# STEP 3: a reply we cannot use? Use a safe default, so the booth never breaks
if reply is None or "caption" not in reply:
    print("(no usable answer from the AI; using a default caption)")
    reply = {"caption": "Smile! Science Fair 2026", "hashtags": ["#MakerFair", "#ScienceFair", "#PhotoBooth"]}
caption = str(reply["caption"])[:90].encode("ascii", "ignore").decode()     # plain letters only
tags = ""
for tag in reply.get("hashtags", [])[:3]:
    tag = str(tag)
    if not tag.startswith("#"):
        tag = "#" + tag                                  # the AI sometimes forgets the #
    tags = tags + tag + " "
print("caption :", caption)
print("hashtags:", tags)

# STEP 4: a white band under the photo with the caption and hashtags
band = cv2.copyMakeBorder(photo, 0, 90, 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
size = 0.75
while cv2.getTextSize(caption, cv2.FONT_HERSHEY_DUPLEX, size, 1)[0][0] > photo.shape[1] - 30:
    size = size - 0.05                                   # a long caption: smaller letters, so it fits
cv2.putText(band, caption, (15, photo.shape[0] + 38), cv2.FONT_HERSHEY_DUPLEX, size, (40, 40, 40), 1, cv2.LINE_AA)
cv2.putText(band, tags.encode("ascii", "ignore").decode(), (15, photo.shape[0] + 72), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (142, 159, 14), 2, cv2.LINE_AA)
ev.save(band, "captioned")
ev.show(band, "caption")
