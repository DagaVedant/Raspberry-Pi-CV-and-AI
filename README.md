# Pi Computer Vision and AI

64 mini projects I built on a Raspberry Pi 5 with its camera. Each one is a small program that changes, measures, tracks or recognises what the camera sees, and shows its picture in a browser.

The projects are grouped into eight topics. Open a topic folder for its README, or open `site/index.html` in a browser for a visual tour. [TEXTBOOK.md](TEXTBOOK.md) links each project to the textbook lab it came from.

| Topic | Mini projects |
|---|---|
| [Photo Effects](photo-effects) | 12 |
| [Camera Measurements](camera-measurements) | 8 |
| [OpenCV Tracking](opencv-tracking) | 9 |
| [Face and Body AI](face-body-ai) | 9 |
| [Auto Enhance](auto-enhance) | 6 |
| [Pose Learning](pose-learning) | 9 |
| [Local AI Assistant](local-ai-assistant) | 4 |
| [AI Photo Booth](ai-photo-booth) | 7 |

## Launcher

`launcher.py` serves a menu page with a card for every mini project. Click a card to run it and see its camera view and controls on the same page. One project runs at a time.

```bash
CAMERA_PROFILE=indoor python3 camera/app.py   # in one terminal, from a topic folder
python3 launcher.py                            # in another, then open http://<pi-address>:8000
```

To try it without a camera, add `--app-args "--source some-video.mp4"`.

## Photo Effects

| | Mini project | What it does |
|---|---|---|
| <img src="photo-effects/blur-and-sharpen/images/blur-sharpen.png" width="140"> | [Blur and Sharpen](photo-effects/blur-and-sharpen) | Blurs and sharpens, with a sharpness score. |
| <img src="photo-effects/boomerang/images/recording.png" width="140"> | [Boomerang](photo-effects/boomerang) | Records two seconds and plays them forwards and backwards. |
| <img src="photo-effects/booth-frame/images/booth-frame.png" width="140"> | [Booth Frame](photo-effects/booth-frame) | Draws a frame and banner on the picture. |
| <img src="photo-effects/cartoon-and-sketch/images/cartoon.png" width="140"> | [Cartoon and Sketch](photo-effects/cartoon-and-sketch) | Makes a cartoon and a pencil sketch. |
| <img src="photo-effects/color-channels/images/alien.png" width="140"> | [Color Channels](photo-effects/color-channels) | Swaps and isolates the colour channels. |
| <img src="photo-effects/color-pop/images/blue.png" width="140"> | [Color Pop](photo-effects/color-pop) | Keeps one colour and greys out the rest. |
| <img src="photo-effects/countdown-capture/images/counting.jpg" width="140"> | [Countdown Capture](photo-effects/countdown-capture) | Counts down and takes a photo. |
| <img src="photo-effects/hue-shift/images/hue-shift.png" width="140"> | [Hue Shift](photo-effects/hue-shift) | Turns every colour around the colour wheel. |
| <img src="photo-effects/invisibility-cloak/images/cloak.gif" width="140"> | [Invisibility Cloak](photo-effects/invisibility-cloak) | Makes a red cloth show the room behind it. |
| <img src="photo-effects/photo-strip/images/strip.png" width="140"> | [Photo Strip](photo-effects/photo-strip) | Joins four photos into a strip. |
| <img src="photo-effects/slow-motion-and-time-lapse/images/hand.png" width="140"> | [Slow Motion and Time-Lapse](photo-effects/slow-motion-and-time-lapse) | Makes a fast and a slow video from one recording. |
| <img src="photo-effects/vintage-filter/images/vintage.png" width="140"> | [Vintage Filter](photo-effects/vintage-filter) | Adds a sepia tone and dark corners. |

## Camera Measurements

| | Mini project | What it does |
|---|---|---|
| <img src="camera-measurements/brightness-meter/images/live.png" width="140"> | [Brightness Meter](camera-measurements/brightness-meter) | Measures how bright the picture is. |
| <img src="camera-measurements/exposure-and-gain/images/10ms-gain4.png" width="140"> | [Exposure and Gain](camera-measurements/exposure-and-gain) | Shows what the two camera settings do. |
| <img src="camera-measurements/focus-measurement/images/live.png" width="140"> | [Focus Measurement](camera-measurements/focus-measurement) | Gives each picture a sharpness score. |
|  | [Frame Rate](camera-measurements/frame-rate) | Times the processing at three picture sizes. |
| <img src="camera-measurements/jpeg-compression/images/quality-95-vs-10.png" width="140"> | [JPEG Compression](camera-measurements/jpeg-compression) | Compares file size and damage at five qualities. |
| <img src="camera-measurements/night-mode/images/comparison.png" width="140"> | [Night Mode](camera-measurements/night-mode) | Averages several pictures to clean up a dark shot. |
| <img src="camera-measurements/noise-measurement/images/gain16.png" width="140"> | [Noise Measurement](camera-measurements/noise-measurement) | Measures the grain at two camera settings. |
|  | [Streaming Bandwidth](camera-measurements/streaming-bandwidth) | Works out the data rate of a picture stream. |

## OpenCV Tracking

| | Mini project | What it does |
|---|---|---|
| <img src="opencv-tracking/air-painter/images/painted.png" width="140"> | [Air Painter](opencv-tracking/air-painter) | Draws by moving a green object. |
| <img src="opencv-tracking/ar-marker-card/images/hat.png" width="140"> | [AR Marker Card](opencv-tracking/ar-marker-card) | Puts a hat on a printed marker. |
|  | [Count the Candies](opencv-tracking/candy-counter) | Counts candies of each colour. |
|  | [Document Scanner](opencv-tracking/document-scanner) | Flattens a photographed page. |
| <img src="opencv-tracking/ghost-trails/images/trails.png" width="140"> | [Ghost Trails](opencv-tracking/ghost-trails) | Leaves fading trails behind movement. |
|  | [Line Crossing Counter](opencv-tracking/line-crossing-counter) | Counts things crossing a line. |
| <img src="opencv-tracking/motion-alarm/images/motion.png" width="140"> | [Motion Alarm](opencv-tracking/motion-alarm) | Wakes up when something moves. |
| <img src="opencv-tracking/photo-on-a-billboard/images/billboard.png" width="140"> | [Your Photo on a Billboard](opencv-tracking/photo-on-a-billboard) | Bends the camera picture onto a billboard. |
|  | [Shape Naming Game](opencv-tracking/shape-naming-game) | Names shapes from their corners. |

## Face and Body AI

| | Mini project | What it does |
|---|---|---|
| <img src="face-body-ai/auto-framing/images/framed.png" width="140"> | [Auto-Framing](face-body-ai/auto-framing) | Zooms to keep a face in frame. |
| <img src="face-body-ai/blink-and-smile-counter/images/counter.png" width="140"> | [Blink and Smile Counter](face-body-ai/blink-and-smile-counter) | Counts blinks and smiles. |
| <img src="face-body-ai/booth-brain/images/countdown.png" width="140"> | [The Booth Brain](face-body-ai/booth-brain) | Runs a booth as a set of states. |
| <img src="face-body-ai/confidence-and-mistakes/images/versions.png" width="140"> | [Confidence and Mistakes](face-body-ai/confidence-and-mistakes) | Shows how sure the model is when wrong. |
| <img src="face-body-ai/face-stickers/images/stickers.png" width="140"> | [Face Stickers](face-body-ai/face-stickers) | Adds sunglasses, a hat and a crown. |
| <img src="face-body-ai/gesture-shutter/images/thumbs-up.png" width="140"> | [Gesture Shutter](face-body-ai/gesture-shutter) | Controls the camera with hand signs. |
| <img src="face-body-ai/prop-detector/images/phone.png" width="140"> | [Prop Detector](face-body-ai/prop-detector) | Finds objects and marks them. |
| <img src="face-body-ai/smile-shutter/images/smile.png" width="140"> | [Smile Shutter](face-body-ai/smile-shutter) | Takes a photo when you smile. |
| <img src="face-body-ai/what-is-it/images/phone.png" width="140"> | [What Is It](face-body-ai/what-is-it) | Names the thing in front of the camera. |

## Auto Enhance

| | Mini project | What it does |
|---|---|---|
| <img src="auto-enhance/ai-picks-filter/images/ai_filter.png" width="140"> | [AI Picks the Filter](auto-enhance/ai-picks-filter) | Lets a local AI choose the filter. |
| <img src="auto-enhance/auto-fix/images/live-off.jpg" width="140"> | [Auto Fix](auto-enhance/auto-fix) | Fixes dark and tinted pictures automatically. |
| <img src="auto-enhance/face-aware-exposure/images/before-after.png" width="140"> | [Face-Aware Exposure](auto-enhance/face-aware-exposure) | Brightens a dark picture for the face in it. |
| <img src="auto-enhance/learned-style/images/before-after.png" width="140"> | [Learned Style](auto-enhance/learned-style) | Predicts settings from example edits. |
| <img src="auto-enhance/low-light-boost/images/low-light.png" width="140"> | [Low Light Boost](auto-enhance/low-light-boost) | Compares two ways to brighten a dark picture. |
| <img src="auto-enhance/manual-adjustment/images/before-after.png" width="140"> | [Manual Adjustment](auto-enhance/manual-adjustment) | Sets brightness, contrast, gamma and saturation by hand. |

## Pose Learning

| | Mini project | What it does |
|---|---|---|
| <img src="pose-learning/air-digit-recognition/images/air_drawing.png" width="140"> | [Air Digit Recognition](pose-learning/air-digit-recognition) | Reads a digit drawn in the air. |
|  | [Confusion Matrix](pose-learning/confusion-matrix) | Shows which poses get mixed up. |
|  | [Decision Tree Classifier](pose-learning/decision-tree-classifier) | Learns yes/no rules that can be read. |
|  | [k-NN Pose Classifier](pose-learning/knn-pose-classifier) | Names a pose by comparing it with examples. |
| <img src="pose-learning/lighting-test/images/dark_and_grainy.png" width="140"> | [Lighting Test](pose-learning/lighting-test) | Finds when the face finder gives up. |
| <img src="pose-learning/neural-network-vs-knn/images/loss_curve.png" width="140"> | [Neural Network vs KNN](pose-learning/neural-network-vs-knn) | Compares a small neural network with KNN. |
|  | [New Person Testing](pose-learning/new-person-testing) | Trains on one person and tests on another. |
| <img src="pose-learning/pose-data-analysis/images/left_wrist.png" width="140"> | [Pose Data Analysis](pose-learning/pose-data-analysis) | Counts the examples and plots where the left wrist is. |
|  | [Pose Data Collection](pose-learning/pose-data-collection) | Saves labelled pose examples. |

## Local AI Assistant

| | Mini project | What it does |
|---|---|---|
| <img src="local-ai-assistant/ask-about-a-photo/images/asked_about.png" width="140"> | [Ask About a Photo](local-ai-assistant/ask-about-a-photo) | Asks two local AI models about one photo. |
| <img src="local-ai-assistant/captions-and-hashtags/images/captioned.png" width="140"> | [Captions and Hashtags](local-ai-assistant/captions-and-hashtags) | Writes a caption and hashtags under a photo. |
|  | [MCP Server](local-ai-assistant/mcp-server) | Offers a photo booth as three tools an AI can call. |
|  | [Text Command Assistant](local-ai-assistant/text-command-assistant) | Runs booth tools from plain requests. |

## AI Photo Booth

| | Mini project | What it does |
|---|---|---|
|  | [Booth State Logic](ai-photo-booth/booth-state-logic) | Follows one visit through the booth's states. |
|  | [Booth Statistics](ai-photo-booth/booth-statistics) | Publishes booth counts over MQTT. |
|  | [Model Quantization](ai-photo-booth/model-quantization) | Makes an image classifier about four times smaller. |
|  | [ONNX Export](ai-photo-booth/onnx-export) | Runs a pose model in a faster engine. |
|  | [QR Code Gallery](ai-photo-booth/qr-code-gallery) | Shows photos with a QR code to download each one. |
|  | [Reliability Testing](ai-photo-booth/reliability-testing) | Checks the booth's rules over 100 random visits. |
|  | [Speed Against Picture Size](ai-photo-booth/speed-vs-picture-size) | Times a detector at four picture sizes. |
