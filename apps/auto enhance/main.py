"""Auto Enhance: this repo's mini projects combined in one live app, picked with web page buttons."""
import math

import cv2
import numpy as np

import os as _os, sys as _sys
_APP = _os.path.dirname(_os.path.abspath(__file__))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_APP)))   # camera_utils.py is at the repo root
import camera_utils as ev
ev.HERE = _APP  # this app's folder holds its data and photos

# STEP 1: start once; heavy objects are built here, not per frame
ev.start("Auto Enhance")
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))  # low light tiles the picture 8 x 8
night = []        # last 8 frames, averaged to remove grain in low light mode
TARGET = 150      # the face brightness face aware mode aims for


# STEP 2: the enhancement functions, copied from the mini projects
def manual(frame, brightness, contrast, gamma, saturation):
    """manual-adjustment: contrast + brightness, then gamma, then saturation in HSV."""
    out = cv2.convertScaleAbs(frame, alpha=contrast, beta=brightness)
    out = cv2.LUT(out, np.array([round(255 * (v / 255) ** gamma) for v in range(256)], np.uint8))
    hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * saturation, 0, 255).astype(np.uint8)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)


def auto_fix(frame):
    """auto-fix: stretch the levels, bring the average to middle grey, then remove colour casts."""
    low, high = np.percentile(frame, 1), np.percentile(frame, 99)
    if high <= low:                                  # a totally flat picture: nothing to stretch
        return frame
    out = np.clip((frame - low) * 255.0 / (high - low), 0, 255).astype(np.uint8)
    gamma = math.log(0.5) / math.log(min(max(out.mean() / 255, 1e-6), 0.999))
    out = cv2.LUT(out, np.array([round(255 * (v / 255) ** gamma) for v in range(256)], np.uint8))
    means = out.reshape(-1, 3).mean(axis=0)         # grey-world white balance
    return np.clip(out * (means.mean() / means), 0, 255).astype(np.uint8)


def low_light(frame):
    """low-light-boost: average the last 8 frames, then brighten V and apply CLAHE tile by tile."""
    night.append(frame.astype(np.float32))
    if len(night) > 8:
        night.pop(0)
    calm = (sum(night) / len(night)).astype(np.uint8)
    hue, sat, value = cv2.split(cv2.cvtColor(calm, cv2.COLOR_BGR2HSV))
    value = clahe.apply(cv2.convertScaleAbs(value, alpha=2.5))
    return cv2.cvtColor(cv2.merge([hue, sat, value]), cv2.COLOR_HSV2BGR)


def face_aware(frame):
    """face-aware-exposure: gamma that moves the face's brightness to TARGET. No face: unchanged."""
    faces = ev.find_faces(frame)
    if not faces:
        return frame, "no face found"
    f = faces[0]
    x, y, w, h = int(f["x"]), int(f["y"]), int(f["w"]), int(f["h"])
    crop = frame[max(y, 0):y + h, max(x, 0):x + w]
    if crop.size == 0:                              # the box fell off the picture: nothing to measure
        return frame, "face box off screen"
    grey = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY).mean()
    gamma = math.log(TARGET / 255) / math.log(min(max(grey, 1), 254) / 255)
    out = cv2.LUT(frame, np.array([round(255 * (v / 255) ** gamma) for v in range(256)], np.uint8))
    cv2.rectangle(out, (x, y), (x + w, y + h), (0, 255, 0), 2)
    return out, f"face {grey:.0f} -> {TARGET} (gamma {gamma:.2f})"


# STEP 3: the live loop; controls are asked for every frame, or the web page misses them
for frame in ev.frames(test="people"):
    mode = ev.choice("mode", ["off", "manual", "auto fix", "low light", "face aware"])
    brightness = ev.slider("brightness", 0, -100, 100)
    contrast = ev.slider("contrast", 1.0, 0.5, 3.0)
    gamma = ev.slider("gamma", 1.0, 0.3, 2.5)
    saturation = ev.slider("saturation", 1.0, 0.0, 2.0)
    save = ev.button("save photo")

    # STEP 4: only the selected mode runs
    out, note = frame, mode
    if mode == "manual":
        out = manual(frame, brightness, contrast, gamma, saturation)
    elif mode == "auto fix":
        out = auto_fix(frame)
    elif mode == "low light":
        out = low_light(frame)
    elif mode == "face aware":
        out, note = face_aware(frame)

    # STEP 5: before and after side by side, with a small label on each half
    pair = np.hstack([frame, out])
    ev.write(pair, "before", 8, 34)
    ev.write(pair, note, frame.shape[1] + 8, 34)
    if save:
        print("saved:", ev.save_photo(pair, "app"))
    ev.show(pair, "app")
