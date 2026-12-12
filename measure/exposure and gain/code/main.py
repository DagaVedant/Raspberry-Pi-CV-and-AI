"""
Exposure and Gain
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

# STEP 1: start, and turn off the camera's automatic exposure
ev.start("Exposure and gain")
ev.camera_controls({"AeEnable": False})
last = (0, 0)

for frame in ev.frames(test="booth"):
    # STEP 2: two sliders: exposure in milliseconds, gain as a multiplier
    exposure_ms = ev.slider("exposure (ms)", 10, 1, 60)
    gain = ev.slider("gain", 1.0, 1.0, 8.0)

    # STEP 3: send new settings to the camera only when a slider moved
    if (exposure_ms, gain) != last:
        ev.camera_controls({"ExposureTime": exposure_ms * 1000, "AnalogueGain": gain})
        last = (exposure_ms, gain)

    # STEP 4: no real camera? Pretend: brightness grows with exposure x gain, and gain adds grain
    if ev.is_test():
        light = frame.astype(np.float32) * exposure_ms * gain / 10
        grain = np.random.normal(0, 2 * gain, frame.shape)
        frame = np.clip(light + grain, 0, 255).astype(np.uint8)

    # STEP 5: measure and show
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    ev.write(frame, f"{exposure_ms} ms  x{gain:.1f}  light {grey.mean():.0f}", 20, 40, 0.8)
    ev.show(frame, "exposure")

print(f"settings: {exposure_ms} ms, gain {gain:.1f}; picture brightness {grey.mean():.0f}")
ev.save(frame, "exposure")
