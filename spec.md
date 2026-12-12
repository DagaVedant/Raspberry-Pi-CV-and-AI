# Reorganize: five themes, shared camera code, easier site

## Goal
Make the 64 mini projects easy to find. Regroup the eight topic folders into five themes by what you see, move the folders in git, and update the site, README, textbook table and launcher to match.

## Decisions
- Themes (folders, lowercase single words, no hyphens): `filters` (17), `measure` (13), `automate` (12), `ai` (17), `booth` (5).
- Mini project folders keep their names but hyphens become spaces ("blur and sharpen").
- Each project gets a level: Easy, Medium or Hard.
  - Easy: one idea, runs on a live camera.
  - Medium: several steps or a trained model.
  - Hard: extra tools, data collection or a full system.
- One shared `camera_utils.py` and `camera/` at the repo root. The three current versions are merged; every project's path setup changes to import from the root.
- Git: new commits on top of the 153 existing ones that move the folders. No history rewrite, no force push.
- Site: a home page like an Apple product line, plus one real page per theme (`filters`, `measure`, `automate`, `ai`, `booth`) with its own URL, header, level labels, search and filters. No pop-up sheet: clicking a project card goes to that project's folder on GitHub. The Pages URL stays the same. A textbook page keeps the lab table.
- Repo goes public (you chose this) so the GitHub links work; I do that last, after the build is pushed and checked.
- README, TEXTBOOK.md, `projects.json`, `site/projects.js`, `launcher.py` and `launcher/index.html` all point to the new paths.
- Testing: no Pi, so run every project locally with a generated video and `--test`. Projects needing packages that are not installed here get an import and syntax check only, and the report says which.

## Assignment (E, M, H)
- filters: blur-and-sharpen E, boomerang E, booth-frame E, cartoon-and-sketch E, color-channels E, color-pop E, countdown-capture E, hue-shift E, photo-strip E, vintage-filter E, invisibility-cloak M, slow-motion-and-time-lapse M, face-stickers M, ghost-trails M, air-painter M, photo-on-a-billboard M, ar-marker-card H
- measure: brightness-meter E, exposure-and-gain E, focus-measurement E, frame-rate E, jpeg-compression E, streaming-bandwidth E, night-mode M, noise-measurement M, candy-counter M, line-crossing-counter M, shape-naming-game M, document-scanner M, speed-vs-picture-size M
- automate: motion-alarm E, manual-adjustment E, smile-shutter M, gesture-shutter M, auto-framing M, blink-and-smile-counter M, auto-fix M, face-aware-exposure M, low-light-boost M, ai-picks-filter H, learned-style H, text-command-assistant H
- ai: pose-data-collection M, pose-data-analysis M, knn-pose-classifier M, decision-tree-classifier M, confusion-matrix M, new-person-testing M, lighting-test M, what-is-it M, prop-detector M, ask-about-a-photo M, captions-and-hashtags M, neural-network-vs-knn H, air-digit-recognition H, confidence-and-mistakes H, mcp-server H, model-quantization H, onnx-export H
- booth: booth-state-logic M, qr-code-gallery M, reliability-testing M, booth-brain H, booth-statistics H

## Risks
- Spaces in folder names need quoting in the launcher, scripts and URLs; test each path.
- The three `camera_utils.py` versions differ; the merged one must keep every project working.
- Other things that may be mixed per topic (requirements.txt, data/) are merged per theme.

## Out of scope
Pi hardware tests, new projects, history rewrite, changing project code beyond import paths.
