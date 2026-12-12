"""
Document Scanner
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

# STEP 1: start; one picture of a page photographed at an angle
ev.start("Document scanner")
photo = ev.picture(test="document")

# STEP 2: the page is the biggest bright shape: threshold, then the biggest outline
grey = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)
_, bright = cv2.threshold(grey, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
contours, _ = cv2.findContours(bright, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
page = max(contours, key=cv2.contourArea)

# STEP 3: simplify the outline to 4 corners
corners = cv2.approxPolyDP(page, 0.02 * cv2.arcLength(page, True), True).reshape(-1, 2)
print("corners found:", len(corners))

# STEP 4: sort them: top-left has the smallest x + y, bottom-right the largest;
# top-right has the smallest y - x, bottom-left the largest
total = corners.sum(axis=1)
diff = corners[:, 1] - corners[:, 0]
src = np.float32([corners[np.argmin(total)], corners[np.argmin(diff)], corners[np.argmax(total)], corners[np.argmax(diff)]])

# STEP 5: where they should go: an upright A4-shaped page (width : height = 1 : 1.41)
dst = np.float32([[0, 0], [420, 0], [420, 594], [0, 594]])
warp = cv2.getPerspectiveTransform(src, dst)
flat = cv2.warpPerspective(photo, warp, (420, 594))

# STEP 6: a clean "scanned" look: an adaptive threshold
scan = cv2.adaptiveThreshold(cv2.cvtColor(flat, cv2.COLOR_BGR2GRAY), 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 10)
cv2.polylines(photo, [src.astype(np.int32)], True, (0, 255, 0), 3)
print("page corners (TL, TR, BR, BL):", src.astype(int).tolist())
ev.save(photo, "found_page")
ev.save(np.hstack([flat, cv2.cvtColor(scan, cv2.COLOR_GRAY2BGR)]), "scanned")
ev.show(photo, "found")
