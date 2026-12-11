const PROJECTS=[
 {
  "id": "blur-and-sharpen",
  "folder": "photo-effects/blur-and-sharpen",
  "topic": "Photo Effects",
  "title": "Blur and Sharpen",
  "intro": "I compared a blurred picture, the original picture and a sharpened picture from the same camera frame. I also measured how sharp each of them is.",
  "one": "Blurs and sharpens, with a sharpness score.",
  "how": [
   "A slider sets the blur size from 1 to 51, and the program makes the size an odd number.",
   "The blurred picture is made with a Gaussian blur of that size.",
   "The sharpened picture uses a small 3 x 3 kernel: 5 times the pixel minus its 4 neighbours.",
   "All three pictures are shown side by side in the browser.",
   "The program measures the sharpness by counting how strong the edges are in each picture."
  ],
  "result": "Sharpening makes the picture much crisper (815 against 65 for the original), while the blur removes almost all edges (4).",
  "media": "media/blur-and-sharpen.jpg",
  "video": false,
  "run": "python blur-and-sharpen/code/main.py",
  "thumb": "photo-effects/blur-and-sharpen/images/blur-sharpen.png"
 },
 {
  "id": "boomerang",
  "folder": "photo-effects/boomerang",
  "topic": "Photo Effects",
  "title": "Boomerang",
  "intro": "In this mini project I made a boomerang clip that plays my movement forwards and backwards.",
  "one": "Records two seconds and plays them forwards and backwards.",
  "how": [
   "A button starts the recording, and the pictures are collected while a REC label shows on screen.",
   "It stops after 30 pictures, which is 2 seconds at 15 fps.",
   "The clip plays forwards and backwards, and then that pair again.",
   "The finished clip is saved as an mp4 video at 15 fps."
  ],
  "result": "I ran it on a recording of me waving my hand. It saved 1 clip with 120 pictures, 8.0 seconds long.",
  "media": "media/boomerang.jpg",
  "video": false,
  "run": "python boomerang/code/main.py",
  "thumb": "photo-effects/boomerang/images/recording.png"
 },
 {
  "id": "booth-frame",
  "folder": "photo-effects/booth-frame",
  "topic": "Photo Effects",
  "title": "Booth Frame",
  "intro": "I wanted to turn a picture into a photo booth style frame, like the ones you get at an event. I drew a border, a banner with text, a date stamp and a small logo straight onto the picture.",
  "one": "Draws a frame and banner on the picture.",
  "how": [
   "The program draws a thick border rectangle around the whole picture.",
   "It adds a filled banner at the bottom with the text \"SCIENCE FAIR 2026\" on it.",
   "It stamps the date and time from the computer's clock in the top corner.",
   "It draws a small logo from two circles and a line in the top corner.",
   "Every frame gets the same frame drawn on it before it is shown."
  ],
  "result": "The picture was 1280 x 720 pixels and the banner covered the bottom of the frame, from y = 650 to 720.",
  "media": "media/booth-frame.jpg",
  "video": false,
  "run": "python booth-frame/code/main.py",
  "thumb": "photo-effects/booth-frame/images/booth-frame.png"
 },
 {
  "id": "cartoon-and-sketch",
  "folder": "photo-effects/cartoon-and-sketch",
  "topic": "Photo Effects",
  "title": "Cartoon and Sketch",
  "intro": "I made two ways to turn the live camera picture into art: a cartoon look and a pencil sketch. A choice in the browser switches between the two.",
  "one": "Makes a cartoon and a pencil sketch.",
  "how": [
   "The cartoon first smooths the picture, but only between similar colours, so flat areas stay flat.",
   "Then it finds the dark edges in a grey copy of the picture and turns them into black lines.",
   "The lines and the smooth picture are combined into the cartoon.",
   "The pencil sketch divides the grey picture by a blurred, inverted copy of itself.",
   "Both results are saved next to the original picture."
  ],
  "result": "The program saved two pictures from the same camera frame: the original next to the cartoon, and the original next to the pencil sketch.",
  "media": "media/cartoon-and-sketch.jpg",
  "video": false,
  "run": "python cartoon-and-sketch/code/main.py",
  "thumb": "photo-effects/cartoon-and-sketch/images/cartoon.png"
 },
 {
  "id": "color-channels",
  "folder": "photo-effects/color-channels",
  "topic": "Photo Effects",
  "title": "Color Channels",
  "intro": "I wanted to see what happens to a picture when I take it apart into its color channels and put them back together in a different order. I tried three strange looks and saved one picture of each.",
  "one": "Swaps and isolates the colour channels.",
  "how": [
   "The program splits each picture into its three color channels: blue, green and red.",
   "Each channel on its own is a grey picture of how much of that color is in the scene.",
   "You choose a filter, and the program puts the channels back together in a new order.",
   "\"swap red/blue\" exchanges two channels, \"alien\" moves green into the red place, and \"red only\" keeps just the red channel and sets the other two to zero.",
   "The three channels are shown small, stacked, next to the result."
  ],
  "result": "I pointed the camera at a book and a cup on a desk. The average value of the three channels was 63 for blue, 64 for green and 53 for red.",
  "media": "media/color-channels.jpg",
  "video": false,
  "run": "python color-channels/code/main.py",
  "thumb": "photo-effects/color-channels/images/alien.png"
 },
 {
  "id": "color-pop",
  "folder": "photo-effects/color-pop",
  "topic": "Photo Effects",
  "title": "Color Pop",
  "intro": "I wanted to keep one color in a picture and turn everything else grey, the way some photos keep a red heart in color. I tried it with three different colors.",
  "one": "Keeps one colour and greys out the rest.",
  "how": [
   "You choose one color to keep, such as red, yellow, green, blue, orange or purple.",
   "The program makes a mask of the pixels whose hue is in that color's range and that are colorful enough.",
   "The whole picture is turned grey.",
   "The colored pixels are copied back on top through the mask, like a stencil.",
   "The program measures and prints what share of the picture the color covers."
  ],
  "result": "I tried three colors on the live view of a book and a cup on a desk. Blue covered the most of the picture at 13.5 %, then yellow with 3.8 % and red with 0.9 %.",
  "media": "media/color-pop.jpg",
  "video": false,
  "run": "python color-pop/code/main.py",
  "thumb": "photo-effects/color-pop/images/blue.png"
 },
 {
  "id": "countdown-capture",
  "folder": "photo-effects/countdown-capture",
  "topic": "Photo Effects",
  "title": "Countdown Capture",
  "intro": "I made a photo booth button that counts down 3 seconds before it takes a photo. When the countdown ends, the photo is saved and the screen flashes white.",
  "one": "Counts down and takes a photo.",
  "how": [
   "The program shows the live camera picture with a \"take photo\" button.",
   "When I press the button, the program starts counting down from 3.",
   "Every second, a big number (3, 2 or 1) is written on the screen.",
   "The program keeps a copy of the picture with nothing written on it, so the number does not end up in the photo.",
   "When the time is up, the program saves the clean photo, flashes the screen white and goes back to waiting for the next press."
  ],
  "result": "I pressed the button once and the program took 1 photo of the book and the cup on the desk. It saved the photo without the countdown number on it.",
  "media": "media/countdown-capture.jpg",
  "video": false,
  "run": "python countdown-capture/code/main.py",
  "thumb": "photo-effects/countdown-capture/images/counting.jpg"
 },
 {
  "id": "hue-shift",
  "folder": "photo-effects/hue-shift",
  "topic": "Photo Effects",
  "title": "Hue Shift",
  "intro": "I wanted to change all the colors in a picture at once by moving them around the color wheel. I added two sliders so I can shift the hue and change the saturation live.",
  "one": "Turns every colour around the colour wheel.",
  "how": [
   "The program changes the picture from blue, green, red into hue, saturation and value.",
   "A slider adds a fixed amount to the hue of every pixel.",
   "The hue wraps around, so a shift past the end comes back to the start.",
   "A second slider multiplies the saturation to make the colors stronger or weaker.",
   "The changed picture is shown side by side with the original."
  ],
  "result": "I shifted the hue by 60 steps, which is 120 degrees, and left the saturation unchanged.",
  "media": "media/hue-shift.jpg",
  "video": false,
  "run": "python hue-shift/code/main.py",
  "thumb": "photo-effects/hue-shift/images/hue-shift.png"
 },
 {
  "id": "invisibility-cloak",
  "folder": "photo-effects/invisibility-cloak",
  "topic": "Photo Effects",
  "title": "Invisibility Cloak",
  "intro": "In this mini project I made a cloak that hides a red cloth, so only the room behind it shows.",
  "one": "Makes a red cloth show the room behind it.",
  "how": [
   "The first 30 pictures of the empty room are learned, and their median ignores anyone who passes by.",
   "A colour mask finds strong red in every new picture; only strong red counts as cloak, so skin is not picked up.",
   "Where the cloak is, the saved room is shown instead.",
   "The saved room's brightness is matched to the current picture, because the camera changed its exposure when the towel came in."
  ],
  "result": "I ran it on a recording of me with a red towel. It learned the room from 30 pictures and hid the cloak in 240 pictures; at most 65 % of the picture vanished.",
  "media": "media/invisibility-cloak.mp4",
  "video": true,
  "run": "python invisibility-cloak/code/main.py",
  "thumb": "photo-effects/invisibility-cloak/images/cloak.gif"
 },
 {
  "id": "photo-strip",
  "folder": "photo-effects/photo-strip",
  "topic": "Photo Effects",
  "title": "Photo Strip",
  "intro": "I made a photo booth that takes 4 square photos one by one and stacks them into a strip, like the photo strips you get in a photo booth machine.",
  "one": "Joins four photos into a strip.",
  "how": [
   "Every camera picture is cut into a square from the middle of the frame.",
   "The square is made smaller, 300 x 300 pixels.",
   "Every press of the \"snap\" button adds one square to the strip, up to 4 squares.",
   "The screen shows how many squares are taken, like \"2 / 4\".",
   "When all 4 squares are in, each one gets a white border and they are stacked on top of each other into one strip.",
   "The finished strip is saved and the counter starts again from 0."
  ],
  "result": "I pressed the snap button 4 times and the program made one strip. The 4 squares with their white borders stack up to a strip 324 x 1296 pixels.",
  "media": "media/photo-strip.jpg",
  "video": false,
  "run": "python photo-strip/code/main.py",
  "thumb": "photo-effects/photo-strip/images/strip.png"
 },
 {
  "id": "slow-motion-and-time-lapse",
  "folder": "photo-effects/slow-motion-and-time-lapse",
  "topic": "Photo Effects",
  "title": "Slow Motion and Time-Lapse",
  "intro": "In this mini project I made two videos of one recording: one that plays slowly and one that plays fast.",
  "one": "Makes a fast and a slow video from one recording.",
  "how": [
   "Every camera picture is kept in a list, and every tenth picture also goes into a second list.",
   "The time-lapse plays the second list at the normal 15 fps, so only every tenth moment is shown and time speeds up.",
   "The slow motion plays every picture at 4 fps, so the same moment takes much longer.",
   "The camera ran at about 15 pictures per second."
  ],
  "result": "I ran it on a 15 second recording of me moving my hand. It recorded 225 pictures, 15.0 seconds of real time. The time-lapse had 22 pictures at 15 fps, so it was 1.5 seconds long. The slow motion had 225 pictures at 4 fps, so it was 56.2 seconds long.",
  "media": "media/slow-motion-and-time-lapse.jpg",
  "video": false,
  "run": "python slow-motion-and-time-lapse/code/main.py",
  "thumb": "photo-effects/slow-motion-and-time-lapse/images/hand.png"
 },
 {
  "id": "vintage-filter",
  "folder": "photo-effects/vintage-filter",
  "topic": "Photo Effects",
  "title": "Vintage Filter",
  "intro": "I made the live camera picture look like an old photo, with sepia colours, darker corners and film grain.",
  "one": "Adds a sepia tone and dark corners.",
  "how": [
   "A matrix changes every pixel into brownish sepia colours.",
   "A slider sets the vignette strength from 0 to 1.",
   "The vignette keeps the middle bright and makes the corners darker.",
   "Random film grain is added to every pixel, and the picture is kept within 0 to 255.",
   "The original and the vintage picture are shown side by side in the browser."
  ],
  "result": "I ran it with the vignette at 0.6, so the corners are 40 % as bright as the middle. The sepia colours and the grain make the picture look like an old print.",
  "media": "media/vintage-filter.jpg",
  "video": false,
  "run": "python vintage-filter/code/main.py",
  "thumb": "photo-effects/vintage-filter/images/vintage.png"
 },
 {
  "id": "brightness-meter",
  "folder": "camera-measurements/brightness-meter",
  "topic": "Camera Measurements",
  "title": "Brightness Meter",
  "intro": "I measured how bright the camera picture is, and how much of it is lost in black or burnt to white.",
  "one": "Measures how bright the picture is.",
  "how": [
   "The program turns each picture into gray, one number from 0 to 255 per pixel.",
   "The average of those numbers is the brightness.",
   "It counts the pixels that are almost black and almost white.",
   "It draws a bar on the picture that is as long as the brightness."
  ],
  "result": "The only lamp was a monitor showing a white screen. Over 60 pictures the darkest average was 61 and none of the picture was burnt out.",
  "media": "media/brightness-meter.jpg",
  "video": false,
  "run": "python brightness-meter/code/main.py",
  "thumb": "camera-measurements/brightness-meter/images/live.png"
 },
 {
  "id": "exposure-and-gain",
  "folder": "camera-measurements/exposure-and-gain",
  "topic": "Camera Measurements",
  "title": "Exposure and Gain",
  "intro": "I changed how long the camera collects light and how much it amplifies the signal, and compared the pictures.",
  "one": "Shows what the two camera settings do.",
  "how": [
   "The program turns off automatic exposure.",
   "Exposure is how long the sensor collects light for each picture.",
   "Gain is how much the signal from the sensor is multiplied.",
   "It writes both settings and the brightness on the picture."
  ],
  "result": "The only lamp was two monitors showing a white screen. | Exposure | Gain | Brightness | |---|---|---| | 5 ms | 1 | 2 | | 30 ms | 1 | 14 | | 10 ms | 4 | 16 | | 30 ms | 8 | 61 |",
  "media": "media/exposure-and-gain.jpg",
  "video": false,
  "run": "python exposure-and-gain/code/main.py",
  "thumb": "camera-measurements/exposure-and-gain/images/10ms-gain4.png"
 },
 {
  "id": "focus-measurement",
  "folder": "camera-measurements/focus-measurement",
  "topic": "Camera Measurements",
  "title": "Focus Measurement",
  "intro": "I wanted a program that can say whether a picture is sharp or blurry with one number. I watched it run live on a desk scene.",
  "one": "Gives each picture a sharpness score.",
  "how": [
   "The program finds the edges in a picture, the places where brightness changes suddenly.",
   "A sharp picture has strong edges, so the edge numbers are spread out a lot.",
   "A blurry picture has soft edges, so its edge numbers are all similar.",
   "The score is how spread out the edge numbers are (the variance of the Laplacian).",
   "Live, it colors the picture green or red depending on whether the score is above a limit you set with a slider."
  ],
  "result": "The live score of 52 is below the limit of 100, so the program calls the picture too blurry, even though the lettering looks readable: a dim picture has weak edges, so the limit has to suit the light.",
  "media": "media/focus-measurement.jpg",
  "video": false,
  "run": "python focus-measurement/code/main.py",
  "thumb": "camera-measurements/focus-measurement/images/live.png"
 },
 {
  "id": "frame-rate",
  "folder": "camera-measurements/frame-rate",
  "topic": "Camera Measurements",
  "title": "Frame Rate",
  "intro": "I timed how long the picture processing takes on the Pi, so I know how many pictures per second each kind of work allows.",
  "one": "Times the processing at three picture sizes.",
  "how": [
   "The program takes pictures from the camera one after another.",
   "For each picture it picks a size and an amount of blur, then does that work on the picture.",
   "It times only the processing, from the start of the work to the end of it.",
   "It divides 1000 ms by the time to get the pictures per second that the work allows.",
   "It prints a table with the time and the fps for every combination."
  ],
  "result": "These times only measure the processing of the pictures on the Pi, not the camera. A small picture with no extra work is very fast, while a heavy blur on a big picture is the slowest. | Size and work | ms per picture | Up to fps | |---|---|---| | 320 x 240, none | 1.2 | 867 | | 320 x 240, blur | 2.5 | 394 | | 320 x 240, heavy blur | 8.0 | 126 | | 640 x 480, none | 1.9 | 517 | | 640 x 480, blur | 4.1 | 246 | | 640 x 480, heavy blur | 17.9 | 56 | | 1280 x 960, none | 2.6 | 378 | | 1280 x 960, blur | 12.1 | 83 | | 1280 x 960, heavy blur | 74.8 | 13 |",
  "media": null,
  "video": false,
  "run": "python frame-rate/code/main.py",
  "thumb": null
 },
 {
  "id": "jpeg-compression",
  "folder": "camera-measurements/jpeg-compression",
  "topic": "Camera Measurements",
  "title": "JPEG Compression",
  "intro": "I saved one photo as JPEG at five different qualities and compared the file sizes, the errors and the pictures.",
  "one": "Compares file size and damage at five qualities.",
  "how": [
   "The program takes one picture with the camera and prints its size in KB.",
   "It saves the same photo as JPEG at qualities 95, 75, 50, 25 and 10.",
   "For each file it measures the size and the average error against the original photo.",
   "It also saves the photo as PNG, which keeps every pixel exactly.",
   "Finally it cuts the middle of the picture out at quality 95 and at quality 10 and puts the two pieces side by side."
  ],
  "result": "The photo shows a book and a cup on a desk taken with the Raspberry Pi camera, with a white monitor screen as the lamp. The raw photo is 2700 KB. A lower quality makes the file much smaller, but the average error grows. PNG keeps every pixel exactly and is 1049.3 KB. | Quality | File size | Smaller than raw | Average error | |---|---|---|---| | 95 | 144.6 KB | 19 x | 0.19 | | 75 | 80.1 KB | 34 x | 0.86 | | 50 | 47.7 KB | 57 x | 1.92 | | 25 | 35.6 KB | 76 x | 2.87 | | 10 | 24.5 KB | 110 x | 5.96 |",
  "media": "media/jpeg-compression.jpg",
  "video": false,
  "run": "python jpeg-compression/code/main.py",
  "thumb": "camera-measurements/jpeg-compression/images/quality-95-vs-10.png"
 },
 {
  "id": "night-mode",
  "folder": "camera-measurements/night-mode",
  "topic": "Camera Measurements",
  "title": "Night Mode",
  "intro": "I tried to make a dark room picture look brighter without making it look noisier. I compared a picture that was just brightened with one where I first averaged several pictures together.",
  "one": "Averages several pictures to clean up a dark shot.",
  "how": [
   "The program keeps the last 10 pictures in a list and averages them into one picture.",
   "Averaging cancels out random grain, because grain changes from picture to picture.",
   "Both the averaged picture and the single latest picture are brightened 3 times.",
   "The two pictures are shown side by side in the browser.",
   "The program measures the grain in each picture by comparing it with a smoothed copy of itself."
  ],
  "result": "The camera was held at 100 ms exposure with gain 16. Night mode has less grain than plain brightening (2.8 against 3.1), so stacking pictures does help a little in the dark.",
  "media": "media/night-mode.jpg",
  "video": false,
  "run": "python night-mode/code/main.py",
  "thumb": "camera-measurements/night-mode/images/comparison.png"
 },
 {
  "id": "noise-measurement",
  "folder": "camera-measurements/noise-measurement",
  "topic": "Camera Measurements",
  "title": "Noise Measurement",
  "intro": "I wanted a single number that says how grainy a dark picture is. I measured it in two settings of the camera: a short exposure with high gain, and a long exposure with low gain.",
  "one": "Measures the grain at two camera settings.",
  "how": [
   "The program compares each picture with the previous one.",
   "Since the scene is still, any difference between the two pictures is mostly grain.",
   "It measures how spread out those differences are (the standard deviation).",
   "It divides by about 1.41, because two noisy pictures were compared.",
   "The current noise and the light level are written on the picture, and the average is printed at the end."
  ],
  "result": "The pictures show a book and a cup on a desk in a dark room. Below 2 counts as clean and above 6 counts as grainy, so both runs are clean, but the long exposure is calmer (0.7 against 1.1). | Run | Average noise | Average light | |---|---|---| | Gain 2, 800 ms | 0.7 | 14 | | Gain 16, 100 ms | 1.1 | 14 |",
  "media": "media/noise-measurement.jpg",
  "video": false,
  "run": "python noise-measurement/code/main.py",
  "thumb": "camera-measurements/noise-measurement/images/gain16.png"
 },
 {
  "id": "streaming-bandwidth",
  "folder": "camera-measurements/streaming-bandwidth",
  "topic": "Camera Measurements",
  "title": "Streaming Bandwidth",
  "intro": "I measured how much network data a picture stream needs at different sizes and JPEG qualities.",
  "one": "Works out the data rate of a picture stream.",
  "how": [
   "The program takes one picture with the camera.",
   "It resizes the picture to three widths: 320, 640 and 1280 pixels.",
   "Each size is saved as JPEG at qualities 90, 70 and 40.",
   "It turns each file size into bits and multiplies by 15 or 30 pictures per second.",
   "The result is the network data rate that the stream would need."
  ],
  "result": "Size and quality change the data rate a lot. The biggest picture at quality 90 needs 35.52 Mbit/s at 30 fps, while 640 x 480 at quality 70 needs only 7.34 Mbit/s. The program also prints a tip: 640 x 480 at quality 70 is a good booth preview, and the photo itself can be saved at full size. | Size | Quality | KB per picture | Mbit/s at 15 fps | Mbit/s at 30 fps | |---|---|---|---|---| | 320 x 240 | 90 | 20.2 | 2.48 | 4.97 | | 320 x 240 | 70 | 11.1 | 1.36 | 2.73 | | 320 x 240 | 40 | 7.5 | 0.92 | 1.83 | | 640 x 480 | 90 | 55.9 | 6.87 | 13.74 | | 640 x 480 | 70 | 29.9 | 3.67 | 7.34 | | 640 x 480 | 40 | 19.8 | 2.44 | 4.88 | | 1280 x 960 | 90 | 144.5 | 17.76 | 35.52 | | 1280 x 960 | 70 | 84.7 | 10.41 | 20.82 | | 1280 x 960 | 40 | 55.4 | 6.81 | 13.62 |",
  "media": null,
  "video": false,
  "run": "python streaming-bandwidth/code/main.py",
  "thumb": null
 },
 {
  "id": "air-painter",
  "folder": "opencv-tracking/air-painter",
  "topic": "OpenCV Tracking",
  "title": "Air Painter",
  "intro": "In this mini project I made a canvas that I can draw on by waving a pen in front of the camera.",
  "one": "Draws by moving a green object.",
  "how": [
   "A colour mask finds the green pen cap in each picture.",
   "The centre of the biggest green blob is the brush position.",
   "A thick white line is drawn on a black canvas from the last position to the new one.",
   "The canvas is mixed into the camera picture so I can see what I paint.",
   "A clear button empties the canvas."
  ],
  "result": "I ran it on a recording where I moved a green marker. It painted 10 points, and the line is short and angular because the marker was only picked up part of the time.",
  "media": "media/air-painter.jpg",
  "video": false,
  "run": "python air-painter/code/main.py",
  "thumb": "opencv-tracking/air-painter/images/painted.png"
 },
 {
  "id": "ar-marker-card",
  "folder": "opencv-tracking/ar-marker-card",
  "topic": "OpenCV Tracking",
  "title": "AR Marker Card",
  "intro": "In this mini project I made a party hat that sticks to a printed marker card, like a simple augmented reality trick.",
  "one": "Puts a hat on a printed marker.",
  "how": [
   "A detector finds markers from a family of 4 x 4 square markers, along with their corners and ID numbers.",
   "The 4 corners give the marker's centre and its width in pixels.",
   "A party hat sticker is placed centred on the marker, just above its top edge, and as wide as the marker.",
   "A green outline is drawn around the marker and its ID number is written below it.",
   "An option can generate the marker image so it can be printed."
  ],
  "result": "I ran it on a recording of me holding a printed marker. The marker was seen in 59 pictures, and its width at the end was 307 pixels.",
  "media": "media/ar-marker-card.jpg",
  "video": false,
  "run": "python ar-marker-card/code/main.py",
  "thumb": "opencv-tracking/ar-marker-card/images/hat.png"
 },
 {
  "id": "candy-counter",
  "folder": "opencv-tracking/candy-counter",
  "topic": "OpenCV Tracking",
  "title": "Count the Candies",
  "intro": "In this mini project I made a program that counts how many candies of each colour are in front of the camera.",
  "one": "Counts candies of each colour.",
  "how": [
   "Each colour (red, yellow, green, blue) has its own range of hues, and a mask picks out the pixels inside it.",
   "Only strong colours count, so the saturation has to be above 100.",
   "Blobs smaller than 300 pixels are ignored as specks.",
   "The counted outlines are drawn on the picture in their colour, and the numbers are written at the top."
  ],
  "result": "I ran it on the supplied test picture, not on my own candy. It counted red 5, yellow 4, green 3 and blue 6, a total of 18.",
  "media": null,
  "video": false,
  "run": "python candy-counter/code/main.py",
  "thumb": null
 },
 {
  "id": "document-scanner",
  "folder": "opencv-tracking/document-scanner",
  "topic": "OpenCV Tracking",
  "title": "Document Scanner",
  "intro": "In this mini project I made a scanner that straightens a photographed page and gives it a clean scanned look.",
  "one": "Flattens a photographed page.",
  "how": [
   "A threshold makes the page the biggest bright shape, and its biggest outline is the page.",
   "The outline is simplified to 4 corners, which are sorted into top-left, top-right, bottom-right and bottom-left.",
   "A perspective transform stretches the tilted page onto an upright A4 shape.",
   "An adaptive threshold gives the straightened page a clean black and white scanned look."
  ],
  "result": "I ran it on a drawn test page that is not in this repo. With my own page held in the room it picked up 7 corners instead of 4, because the bright wall merged with the page.",
  "media": null,
  "video": false,
  "run": "python document-scanner/code/main.py",
  "thumb": null
 },
 {
  "id": "ghost-trails",
  "folder": "opencv-tracking/ghost-trails",
  "topic": "OpenCV Tracking",
  "title": "Ghost Trails",
  "intro": "In this mini project I made trails that follow my movement like a ghost.",
  "one": "Leaves fading trails behind movement.",
  "how": [
   "A running average of all the pictures so far acts as the program's memory.",
   "A fade slider sets how long a trail lasts; a small fade means a long memory.",
   "In ghost style the memory mixes in each new picture, and in light painting style it keeps the brightest value."
  ],
  "result": "I ran it on a recording of me moving. With style ghost and fade 0.15, a trail lasts about 7 pictures.",
  "media": "media/ghost-trails.jpg",
  "video": false,
  "run": "python ghost-trails/code/main.py",
  "thumb": "opencv-tracking/ghost-trails/images/trails.png"
 },
 {
  "id": "line-crossing-counter",
  "folder": "opencv-tracking/line-crossing-counter",
  "topic": "OpenCV Tracking",
  "title": "Line Crossing Counter",
  "intro": "In this mini project I made a counter for things that cross a line in front of the camera.",
  "one": "Counts things crossing a line.",
  "how": [
   "A background model learns what is \"not moving\" in the scene.",
   "Moving blobs bigger than 400 pixels each get a centre point.",
   "Every new centre is matched to the nearest centre from the last picture, close enough to be the same object.",
   "If that centre moved from one side of the line to the other, the down or up count goes up."
  ],
  "result": "I ran it on the supplied test video, not on me. It counted 3 crossings down and 2 crossings up.",
  "media": null,
  "video": false,
  "run": "python line-crossing-counter/code/main.py",
  "thumb": null
 },
 {
  "id": "motion-alarm",
  "folder": "opencv-tracking/motion-alarm",
  "topic": "OpenCV Tracking",
  "title": "Motion Alarm",
  "intro": "In this mini project I made an alarm that goes off when too much of the picture moves.",
  "one": "Wakes up when something moves.",
  "how": [
   "Every picture is turned grey and blurred, so tiny flickers do not count.",
   "The difference from the previous picture marks the pixels that changed.",
   "A slider sets the alarm level, and when more than that share of the picture has moved, it wakes up.",
   "The moving pixels are painted red on the picture."
  ],
  "result": "I ran it on a 15 second recording of me moving my hand. It woke up 7 times.",
  "media": "media/motion-alarm.jpg",
  "video": false,
  "run": "python motion-alarm/code/main.py",
  "thumb": "opencv-tracking/motion-alarm/images/motion.png"
 },
 {
  "id": "photo-on-a-billboard",
  "folder": "opencv-tracking/photo-on-a-billboard",
  "topic": "OpenCV Tracking",
  "title": "Your Photo on a Billboard",
  "intro": "In this mini project I made a program that puts my camera picture onto a slanted billboard.",
  "one": "Bends the camera picture onto a billboard.",
  "how": [
   "The program draws a plain dark wall and marks the 4 corners of a slanted billboard on it.",
   "The corners of the camera picture are mapped onto the billboard's corners with a perspective transform.",
   "The bent photo is pasted into the billboard area using a mask of its shape."
  ],
  "result": "I ran it on a recording of me smiling. The billboard area is 41101 pixels.",
  "media": "media/photo-on-a-billboard.jpg",
  "video": false,
  "run": "python photo-on-a-billboard/code/main.py",
  "thumb": "opencv-tracking/photo-on-a-billboard/images/billboard.png"
 },
 {
  "id": "shape-naming-game",
  "folder": "opencv-tracking/shape-naming-game",
  "topic": "OpenCV Tracking",
  "title": "Shape Naming Game",
  "intro": "In this mini project I made a program that names the shapes it sees in front of the camera.",
  "one": "Names shapes from their corners.",
  "how": [
   "A threshold turns the dark shapes on light paper into a mask, and Otsu picks the threshold level by itself.",
   "Shapes smaller than 1000 pixels are ignored.",
   "Each outline is simplified, and its number of corners is counted.",
   "It names a shape triangle, pentagon or hexagon by its corners, circle when it is very round, square or rectangle by how wide it is compared to its height, and anything else by how many corners it has.",
   "The name is written above each shape."
  ],
  "result": "I ran it on a drawn test picture that is not in this repo. I also tried a printed page held in front of the camera: it named the hexagon but called other things 7 or 10 corners.",
  "media": null,
  "video": false,
  "run": "python shape-naming-game/code/main.py",
  "thumb": null
 },
 {
  "id": "auto-framing",
  "folder": "face-body-ai/auto-framing",
  "topic": "Face and Body AI",
  "title": "Auto-Framing",
  "intro": "In this mini project I made a virtual camera that follows a face, like a webcam that keeps the person centred and zoomed in.",
  "one": "Zooms to keep a face in frame.",
  "how": [
   "The program looks at each picture from the recording and finds any faces in it.",
   "If it finds a face, it aims at the middle of the first face and picks a zoom level so the face fills about a third of the picture height.",
   "If nobody is in the picture, it zooms back out and looks at the centre.",
   "Each picture it only moves 10 % of the way towards the target, so the view glides instead of jumping.",
   "It then crops the area around the current aim point, keeps it inside the picture and enlarges it back to full size."
  ],
  "result": "I ran it on a 53 second recording of me. It found a face in 795 pictures, and the final zoom was 1.00 while looking at (867, 473). Because I sat close to the camera, my face was already large and the zoom stayed at 1.00.",
  "media": "media/auto-framing.jpg",
  "video": false,
  "run": "python auto-framing/code/main.py",
  "thumb": "face-body-ai/auto-framing/images/framed.png"
 },
 {
  "id": "blink-and-smile-counter",
  "folder": "face-body-ai/blink-and-smile-counter",
  "topic": "Face and Body AI",
  "title": "Blink and Smile Counter",
  "intro": "In this mini project I made a program that counts how many times I blink and smile in a video.",
  "one": "Counts blinks and smiles.",
  "how": [
   "The program finds the first face in each picture and reads its eye and smile scores.",
   "A blink counts as one when both eye scores go from open to closed, above 0.5, between one picture and the next.",
   "A smile counts the same way, when the smile score crosses 0.5 from below.",
   "Only the moment of the change is counted, so holding a blink or a smile does not add more counts.",
   "It draws the counts and the live scores on the picture as it runs."
  ],
  "result": "I ran it on a 53 second recording of me, where I blinked slowly five times near the end. It saw a face in 771 pictures and counted 27 blinks and 2 smiles. The blink count is much higher than five, because normal blinks are counted too, and scores that hover around 0.5 can count more than once.",
  "media": "media/blink-and-smile-counter.jpg",
  "video": false,
  "run": "python blink-and-smile-counter/code/main.py",
  "thumb": "face-body-ai/blink-and-smile-counter/images/counter.png"
 },
 {
  "id": "booth-brain",
  "folder": "face-body-ai/booth-brain",
  "topic": "Face and Body AI",
  "title": "The Booth Brain",
  "intro": "I built a mini project that runs a photo booth as a small state machine, driven by motion and gestures. I ran it on a recording of me.",
  "one": "Runs a booth as a set of states.",
  "how": [
   "The program measures how much moved between frames, by comparing blurred grey versions.",
   "It waits in IDLE, and moves to READY when more than 1 percent of the picture moves.",
   "In READY, a thumbs up starts a 3 second COUNTDOWN with a big number drawn on screen.",
   "When the countdown ends it saves a photo and shows it in the SHARE state.",
   "After 4 seconds in SHARE it returns to IDLE and waits for the next person.",
   "Every state change is printed with the time it happened."
  ],
  "result": "I ran it on a recording of me. A thumbs up started the countdown, the booth took the photo and then reset:",
  "media": "media/booth-brain.jpg",
  "video": false,
  "run": "python booth-brain/code/main.py",
  "thumb": "face-body-ai/booth-brain/images/countdown.png"
 },
 {
  "id": "confidence-and-mistakes",
  "folder": "face-body-ai/confidence-and-mistakes",
  "topic": "Face and Body AI",
  "title": "Confidence and Mistakes",
  "intro": "I built a mini project that tests how the classifier reacts when a photo gets harder. I ran it on one photo of me holding a notebook.",
  "one": "Shows how sure the model is when wrong.",
  "how": [
   "The program takes one photo and makes four harder versions of it: dark, blurred, upside down and tiny (32 px).",
   "It asks the same YOLO classifier about each version and keeps the best guess and its confidence.",
   "It prints a table of each version, the best guess and how sure the model was.",
   "It makes a small labelled copy of each version with the guess and percentage written on it.",
   "The five copies are pasted into one sheet."
  ],
  "result": "Photo used: me holding a notebook. Every guess was wrong, and the most confident one (upside down) was just as wrong:",
  "media": "media/confidence-and-mistakes.jpg",
  "video": false,
  "run": "python confidence-and-mistakes/code/main.py",
  "thumb": "face-body-ai/confidence-and-mistakes/images/versions.png"
 },
 {
  "id": "face-stickers",
  "folder": "face-body-ai/face-stickers",
  "topic": "Face and Body AI",
  "title": "Face Stickers",
  "intro": "In this mini project I made a program that puts fun stickers on every face in the picture.",
  "one": "Adds sunglasses, a hat and a crown.",
  "how": [
   "I pick a look to place: sunglasses, party hat, crown, or everything.",
   "The program finds every face and the position of its two eyes.",
   "It measures the distance between the eyes and sizes the sunglasses sticker from it.",
   "The hat and crown are placed above the head, also sized from the face.",
   "It shows every picture with the stickers on it, and saves the pictures where I chose everything."
  ],
  "result": "I ran it on a recording of me. Stickers were placed in 525 pictures, and my eyes were 170 pixels apart. I moved the party hat higher and made it smaller, because it covered my face.",
  "media": "media/face-stickers.jpg",
  "video": false,
  "run": "python face-stickers/code/main.py",
  "thumb": "face-body-ai/face-stickers/images/stickers.png"
 },
 {
  "id": "gesture-shutter",
  "folder": "face-body-ai/gesture-shutter",
  "topic": "Face and Body AI",
  "title": "Gesture Shutter",
  "intro": "I built a mini project that takes photos and changes filters using only hand gestures. I ran it on a recording of me making hand gestures.",
  "one": "Controls the camera with hand signs.",
  "how": [
   "The program cycles through four filters: none, grey, warm and cool.",
   "Every frame, the gesture helper reports which hand sign it sees and how sure it is.",
   "If a thumbs up is held for 8 frames in a row, the program saves a photo.",
   "If a victory sign is held for 8 frames in a row, the filter moves to the next one.",
   "The current gesture, its confidence and the active filter are written on the picture."
  ],
  "result": "Run on a recording of me making hand gestures. One photo was taken and the filter changed to grey:",
  "media": "media/gesture-shutter.jpg",
  "video": false,
  "run": "python gesture-shutter/code/main.py",
  "thumb": "face-body-ai/gesture-shutter/images/thumbs-up.png"
 },
 {
  "id": "prop-detector",
  "folder": "face-body-ai/prop-detector",
  "topic": "Face and Body AI",
  "title": "Prop Detector",
  "intro": "I built a mini project that spots the everyday objects the photo booth reacts to. I ran it on a recording of me holding things.",
  "one": "Finds objects and marks them.",
  "how": [
   "The program loads the YOLO object detection model, about 6 MB.",
   "Every frame is checked for objects, keeping only answers the model is at least 40 percent sure about.",
   "Each detection gets a box with its name and confidence drawn on the picture.",
   "Props on the list (cup, cell phone, sports ball, book, teddy bear, bottle, umbrella, backpack) get an orange box and a star, everything else is grey.",
   "It counts how often each kind of object was seen and prints the totals at the end."
  ],
  "result": "I ran it on a recording of me holding things. Summed over all pictures it saw: The phone was found correctly, but my cup was also labelled a cell phone. The star is drawn with OpenCV because the sticker picture the program expected was missing.",
  "media": "media/prop-detector.jpg",
  "video": false,
  "run": "python prop-detector/code/main.py",
  "thumb": "face-body-ai/prop-detector/images/phone.png"
 },
 {
  "id": "smile-shutter",
  "folder": "face-body-ai/smile-shutter",
  "topic": "Face and Body AI",
  "title": "Smile Shutter",
  "intro": "In this mini project I made a camera that takes a photo by itself when everyone in the picture is smiling.",
  "one": "Takes a photo when you smile.",
  "how": [
   "The program scores how much every face in each picture is smiling and writes the score under the chin.",
   "A slider sets how strong the smile must be, and I ran it with the default of 0.5.",
   "It counts how many pictures in a row every face has been smiling above the limit.",
   "As soon as that streak reaches 5, it takes a photo and starts counting again.",
   "It also keeps track of the best \"smallest smile\" it has seen, which is the lowest score among all faces in one picture."
  ],
  "result": "I ran it on a 53 second recording of me. It took 2 photos, and the best smallest smile in a picture was 0.89, against the 0.5 that was needed.",
  "media": "media/smile-shutter.jpg",
  "video": false,
  "run": "python smile-shutter/code/main.py",
  "thumb": "face-body-ai/smile-shutter/images/smile.png"
 },
 {
  "id": "what-is-it",
  "folder": "face-body-ai/what-is-it",
  "topic": "Face and Body AI",
  "title": "What Is It",
  "intro": "I built a mini project that asks a small neural network what each picture shows. I ran it on a recording of me holding things.",
  "one": "Names the thing in front of the camera.",
  "how": [
   "The program loads a YOLO image classifier model, about 6 MB the first time it is downloaded.",
   "For every frame it asks the model what is in the picture.",
   "It reads the model's 5 best guesses, each with a probability from 0 (no idea) to 1 (certain).",
   "The guesses and their percentages are written on the picture as a list.",
   "At the end it prints the 5 best guesses for the last frame."
  ],
  "result": "Run on a recording of me holding things. It was often wrong or unsure:",
  "media": "media/what-is-it.jpg",
  "video": false,
  "run": "python what-is-it/code/main.py",
  "thumb": "face-body-ai/what-is-it/images/phone.png"
 },
 {
  "id": "ai-picks-filter",
  "folder": "auto-enhance/ai-picks-filter",
  "topic": "Auto Enhance",
  "title": "AI Picks the Filter",
  "intro": "In this mini project I asked a local AI model to look at a photo and decide which filter and brightness it should get.",
  "one": "Lets a local AI choose the filter.",
  "how": [
   "The AI may choose between five filters: none, warm, cool, vintage, and black and white.",
   "It asks the model for a JSON answer with the filter, a brightness number from -60 to 60, and a short reason.",
   "It checks the answer: an unknown filter or a bad number falls back to a safe default.",
   "A second check is a simple measurement: if the photo is measured dark but the AI did not brighten it, it uses +40 instead.",
   "It applies the brightness change and the chosen filter, then saves the original and the result side by side."
  ],
  "result": "I used a picture of me from a recording. The AI said filter none and brightness 0, with the reason that the photo is well-balanced with no noticeable overexposure or underexposure. The average brightness stayed at 112 before and after. The photo looks dim to me, so I do not fully agree with the AI.",
  "media": "media/ai-picks-filter.jpg",
  "video": false,
  "run": "python ai-picks-filter/code/main.py",
  "thumb": "auto-enhance/ai-picks-filter/images/ai_filter.png"
 },
 {
  "id": "auto-fix",
  "folder": "auto-enhance/auto-fix",
  "topic": "Auto Enhance",
  "title": "Auto Fix",
  "intro": "I wanted the program to fix a dark or tinted picture on its own, without me moving any sliders. I wrote three simple rules and tried them on my desk.",
  "one": "Fixes dark and tinted pictures automatically.",
  "how": [
   "Auto-levels stretches a dark picture so the darkest and brightest pixels use the whole range.",
   "Auto-gamma works out a gamma value that turns the average light of the picture into middle grey.",
   "Grey-world balancing assumes a scene should average out to grey and pulls the blue, green and red averages together.",
   "The three rules run one after another: auto-levels, then auto-gamma, then grey-world.",
   "In the live view of a book and a cup on a desk, one button switches the auto fix on and off."
  ],
  "result": "The live view with the auto fix switched off and on:",
  "media": "media/auto-fix.jpg",
  "video": false,
  "run": "python auto-fix/code/main.py",
  "thumb": "auto-enhance/auto-fix/images/live-off.jpg"
 },
 {
  "id": "face-aware-exposure",
  "folder": "auto-enhance/face-aware-exposure",
  "topic": "Auto Enhance",
  "title": "Face-Aware Exposure",
  "intro": "In this mini project I made a program that brightens a dark picture just enough for the face inside it.",
  "one": "Brightens a dark picture for the face in it.",
  "how": [
   "It aims for a face brightness of 150, a little brighter than middle grey.",
   "It measures the grey brightness only inside the face box, not in the whole picture.",
   "It works out a gamma correction that moves the face's brightness up to the target.",
   "It applies the correction to the whole picture and checks the face's brightness afterwards.",
   "It draws a green box around the face and shows the before and after pictures side by side."
  ],
  "result": "I ran it on a recording of me in dim light. The face brightness went from 46 to 144, against the target of 150, with a gamma of 0.31, and it fixed 150 pictures. The face got much brighter, but the wall behind me became washed out, because the whole picture is brightened.",
  "media": "media/face-aware-exposure.jpg",
  "video": false,
  "run": "python face-aware-exposure/code/main.py",
  "thumb": "auto-enhance/face-aware-exposure/images/before-after.png"
 },
 {
  "id": "learned-style",
  "folder": "auto-enhance/learned-style",
  "topic": "Auto Enhance",
  "title": "Learned Style",
  "intro": "I trained a small model on example edits, so the program can guess the brightness, contrast and saturation settings that suit a new live picture.",
  "one": "Predicts settings from example edits.",
  "how": [
   "Three numbers describe a scene: the average grey level, the spread of grey levels and the average colourfulness.",
   "An example file that came with the project holds 60 scenes, each labelled with brightness, contrast and saturation.",
   "A K-nearest-neighbours model with 5 neighbours finds the examples most like the current scene and averages their settings.",
   "The predicted settings are applied to the live picture in the same way as manual adjustment.",
   "A save button lets me keep or correct the suggested settings, and new examples are stored for later."
  ],
  "result": "The model learned from the 60 examples that came with the project. For the live dark scene it guessed brightness +64, contrast 1.34 and saturation 0.92 from the scene numbers 17.6, 22.6 and 117.3. The result is brighter but looks washed out.",
  "media": "media/learned-style.jpg",
  "video": false,
  "run": "python learned-style/code/main.py",
  "thumb": "auto-enhance/learned-style/images/before-after.png"
 },
 {
  "id": "low-light-boost",
  "folder": "auto-enhance/low-light-boost",
  "topic": "Auto Enhance",
  "title": "Low Light Boost",
  "intro": "I compared two ways to brighten a dark live picture: a plain multiply and a smarter recipe that first calms the grain and then adds contrast tile by tile.",
  "one": "Compares two ways to brighten a dark picture.",
  "how": [
   "The program keeps the last 8 pictures and averages them into one calm picture, which removes some grain.",
   "Only the brightness channel is changed, so the colours stay the same.",
   "The simple way multiplies the brightness of the newest picture by 3.",
   "The smart way multiplies the brightness by 2.5 and then adds contrast in small tiles with CLAHE on an 8 x 8 grid.",
   "The two pictures are shown side by side in the browser.",
   "The program measures the grain of both results with a Laplacian filter."
  ],
  "result": "Both pictures come out about as bright (47 against 49), but the smart one has less grain (11.3 against 12.5), because averaging the pictures first calms the grain down.",
  "media": "media/low-light-boost.jpg",
  "video": false,
  "run": "python low-light-boost/code/main.py",
  "thumb": "auto-enhance/low-light-boost/images/low-light.png"
 },
 {
  "id": "manual-adjustment",
  "folder": "auto-enhance/manual-adjustment",
  "topic": "Auto Enhance",
  "title": "Manual Adjustment",
  "intro": "I added four sliders to a live camera view, so I can set brightness, contrast, gamma and saturation by hand and see the change at once.",
  "one": "Sets brightness, contrast, gamma and saturation by hand.",
  "how": [
   "The program shows the live picture of a book and a cup on a desk next to the adjusted version.",
   "Four sliders set brightness, contrast, gamma and saturation.",
   "Contrast and brightness are combined in one step: new value = old value x contrast + brightness.",
   "Gamma uses a table of 256 values that is worked out once and then applied to every pixel.",
   "Saturation is changed in the HSV colour space, so the colours keep their hue."
  ],
  "result": "I set brightness 15, contrast 1.3, gamma 0.8 and saturation 1.3 by hand. The picture went from an average light of 60 to 106.",
  "media": "media/manual-adjustment.jpg",
  "video": false,
  "run": "python manual-adjustment/code/main.py",
  "thumb": "auto-enhance/manual-adjustment/images/before-after.png"
 },
 {
  "id": "air-digit-recognition",
  "folder": "pose-learning/air-digit-recognition",
  "topic": "Pose Learning",
  "title": "Air Digit Recognition",
  "intro": "I trained a small neural network to read digits, and then asked it what the example drawing that came with the mini project is.",
  "one": "Reads a digit drawn in the air.",
  "how": [
   "Each training digit is a small 8x8 picture stored as 64 numbers of ink darkness.",
   "The program trains a small neural network on most of the digits and keeps the rest aside to check.",
   "It cuts the example drawing down to a square around the ink.",
   "It shrinks that square to 8x8 and scales the numbers to 0 to 16, like the training digits.",
   "The network guesses a digit, and reports how sure it is and what its second guess is."
  ],
  "result": "The network gets 97.6 % of the 450 digits it never saw during training. On the example drawing it guesses 3, but only 73 % sure, and its second guess is 7.",
  "media": "media/air-digit-recognition.jpg",
  "video": false,
  "run": "python air-digit-recognition/code/main.py --test",
  "thumb": "pose-learning/air-digit-recognition/images/air_drawing.png"
 },
 {
  "id": "confusion-matrix",
  "folder": "pose-learning/confusion-matrix",
  "topic": "Pose Learning",
  "title": "Confusion Matrix",
  "intro": "I trained a KNN pose classifier on a noisier second set of saved example data and made a table of which poses it got right and which ones it mixed up.",
  "one": "Shows which poses get mixed up.",
  "how": [
   "Each example is one pose, stored as 12 numbers and a pose name.",
   "The program reads a second set of saved example data from `testmedia/poses_friend.csv`. These examples are noisier, which makes the mistakes visible.",
   "It uses half of the examples for training and keeps the other half for testing.",
   "A KNN classifier names a test example after the 5 closest training examples.",
   "The matrix has one row and one column per pose: rows are the true pose, columns are what the model said.",
   "It also prints how many test examples of each pose were named correctly."
  ],
  "result": "| Pose | Correct | Percent | |---|---|---| | dab | 20 of 20 | 100 % | | heart | 18 of 20 | 90 % | | superhero | 20 of 20 | 100 % | | t_pose | 20 of 20 | 100 % | | victory | 17 of 20 | 85 % | Four poses were named correctly every time. The only mistakes were heart and victory confusing each other: 2 hearts were called victory and 3 victories were called heart.",
  "media": null,
  "video": false,
  "run": "python confusion-matrix/code/main.py --test",
  "thumb": null
 },
 {
  "id": "decision-tree-classifier",
  "folder": "pose-learning/decision-tree-classifier",
  "topic": "Pose Learning",
  "title": "Decision Tree Classifier",
  "intro": "I trained a small decision tree on the saved pose data and printed the rules it used to tell the poses apart.",
  "one": "Learns yes/no rules that can be read.",
  "how": [
   "Each example is one pose, stored as 12 numbers and a pose name.",
   "The program reads the examples from `testmedia/poses.csv`.",
   "It uses three out of four examples for training and keeps one out of four for testing.",
   "A decision tree asks yes or no questions about the numbers, like \"is the right wrist above a certain height?\".",
   "The tree is allowed at most three questions deep, so it stays small and easy to read.",
   "It prints how often the tree is correct on the test examples, and then the full list of rules."
  ],
  "result": "The tree is correct on 98.0 % of the test examples. With only three questions deep, it uses the wrist positions to sort all five poses, which shows that the poses differ enough for a computer to separate them.",
  "media": null,
  "video": false,
  "run": "python decision-tree-classifier/code/main.py --test",
  "thumb": null
 },
 {
  "id": "knn-pose-classifier",
  "folder": "pose-learning/knn-pose-classifier",
  "topic": "Pose Learning",
  "title": "k-NN Pose Classifier",
  "intro": "In this mini project I made a program that names a body pose by comparing it with saved examples.",
  "one": "Names a pose by comparing it with examples.",
  "how": [
   "It keeps 75 % of the examples to learn from and 25 % to test with.",
   "Training k-NN is just remembering the examples.",
   "A new pose is named by a vote of the most similar examples.",
   "It writes the winning pose and its share of the votes on the picture."
  ],
  "result": "I ran it with the example data and picture that came with the project. It named the T pose in all 90 pictures.",
  "media": null,
  "video": false,
  "run": "python knn-pose-classifier/code/main.py --source your_clip.mp4 --test",
  "thumb": null
 },
 {
  "id": "lighting-test",
  "folder": "pose-learning/lighting-test",
  "topic": "Pose Learning",
  "title": "Lighting Test",
  "intro": "In this mini project I tested how dark and grainy a picture can get before the face finder misses my face.",
  "one": "Finds when the face finder gives up.",
  "how": [
   "It starts with one photo of me.",
   "It makes copies that are darker and darker.",
   "It repeats each step with added grain.",
   "It asks the face finder about every copy and prints a table."
  ],
  "result": "| Light | Grain | Face found | Score | |---|---|---|---| | 100 % | 0 | yes | 0.96 | | 100 % | 12 | yes | 0.88 | | 60 % | 0 | yes | 0.96 | | 60 % | 12 | yes | 0.85 | | 40 % | 0 | yes | 0.95 | | 40 % | 12 | yes | 0.85 | | 25 % | 0 | yes | 0.93 | | 25 % | 12 | no | 0.00 | | 15 % | 0 | yes | 0.90 | | 15 % | 12 | no | 0.00 | | 10 % | 0 | yes | 0.83 | | 10 % | 12 | no | 0.00 | | 6 % | 0 | yes | 0.52 | | 6 % | 12 | no | 0.00 | Without grain the face was still found at 6 % light. With grain it was lost at 25 % light and below.",
  "media": "media/lighting-test.jpg",
  "video": false,
  "run": "python lighting-test/code/main.py --source your_clip.mp4 --test",
  "thumb": "pose-learning/lighting-test/images/dark_and_grainy.png"
 },
 {
  "id": "neural-network-vs-knn",
  "folder": "pose-learning/neural-network-vs-knn",
  "topic": "Pose Learning",
  "title": "Neural Network vs KNN",
  "intro": "I compared a small neural network with k-NN on a harder saved set of pose examples, and showed what happens when a big network gets too few examples.",
  "one": "Compares a small neural network with KNN.",
  "how": [
   "The program loads the saved pose examples and splits them into a practice set and a test set.",
   "The small neural network has one hidden layer of 32 units and practises for up to 600 rounds.",
   "k-NN classifies a new pose by the votes of its 5 closest saved examples.",
   "To show overfitting, a big network practises on only 3 examples of each pose, then takes the same test.",
   "The program plots the loss (how wrong) after every practice round and saves the chart."
  ],
  "result": "The small network and k-NN both score well on examples they did not practise on. The big net was 100 % right on its 12 examples but only 73.8 % on the test set: it memorized them instead of learning. | Model | Train | Test | |---|---|---| | Neural net (32 hidden units, 600 rounds) | 99.2 % | 95.0 % | | k-NN (5 neighbors) | 97.5 % | 93.8 % | | Big net on 12 examples | 100.0 % | 73.8 % |",
  "media": "media/neural-network-vs-knn.jpg",
  "video": false,
  "run": "python neural-network-vs-knn/code/main.py --test",
  "thumb": "pose-learning/neural-network-vs-knn/images/loss_curve.png"
 },
 {
  "id": "new-person-testing",
  "folder": "pose-learning/new-person-testing",
  "topic": "Pose Learning",
  "title": "New Person Testing",
  "intro": "I trained a small pose classifier on one set of saved pose examples and tested it on a second, different set. Then I trained on both sets together to see if the score came back up.",
  "one": "Trains on one person and tests on another.",
  "how": [
   "There are two sets of saved examples, \"me\" and \"friend\", with 200 poses each.",
   "A simple model learns from examples by comparing them to the ones it already knows.",
   "First I split my own examples: it trains on most of them and is tested on the rest it did not see.",
   "Then the same model is tested on the friend's examples without any new training.",
   "Finally it trains on the same part of my examples plus half of the friend's, and is tested on the friend's other half."
  ],
  "result": "The 100 % is on examples from the same person, which is the easy case. On a different person the score drops to 69 %, and training on both people's examples together brings it back up to 95 %.",
  "media": null,
  "video": false,
  "run": "python new-person-testing/code/main.py --test",
  "thumb": null
 },
 {
  "id": "pose-data-analysis",
  "folder": "pose-learning/pose-data-analysis",
  "topic": "Pose Learning",
  "title": "Pose Data Analysis",
  "intro": "I checked a set of 200 saved poses before training anything on it, and plotted where the left wrist is in each one.",
  "one": "Counts the examples and plots where the left wrist is.",
  "how": [
   "Each example is one pose, stored as 12 numbers and a name.",
   "The program counts how many examples each pose has.",
   "It averages the left wrist position for each pose.",
   "It draws one dot per example, with one color per pose.",
   "If the dots form separate groups, a computer should be able to tell the poses apart."
  ],
  "result": "Superhero, T-pose and heart separate clearly. Dab and victory overlap, so the left wrist alone is not enough to tell those two apart. 200 examples, 40 for each pose. Distances are in shoulder widths. A negative y means higher up. | Pose | Average x | Average y | |---|---|---| | Dab | 1.85 | -1.52 | | Heart | 0.47 | -2.28 | | Superhero | 0.69 | 1.50 | | T-pose | 2.27 | -0.03 | | Victory | 1.48 | -2.20 |",
  "media": "media/pose-data-analysis.jpg",
  "video": false,
  "run": "python pose-data-analysis/code/main.py --test",
  "thumb": "pose-learning/pose-data-analysis/images/left_wrist.png"
 },
 {
  "id": "pose-data-collection",
  "folder": "pose-learning/pose-data-collection",
  "topic": "Pose Learning",
  "title": "Pose Data Collection",
  "intro": "In this mini project I made a program that saves labelled examples of body poses for training.",
  "one": "Saves labelled pose examples.",
  "how": [
   "It knows five pose names.",
   "It finds the body points in each picture.",
   "It turns the points into 12 numbers that do not depend on where the person stands.",
   "A button saves the numbers together with the pose name.",
   "At the end it counts the examples of each pose."
  ],
  "result": "I ran it in test mode on the pictures that came with the project, so the poses are not mine. The three saved examples have nearly the same numbers, so their labels do not describe three different poses. This run only shows that saving works.",
  "media": null,
  "video": false,
  "run": "python pose-data-collection/code/main.py --source your_clip.mp4 --test",
  "thumb": null
 },
 {
  "id": "ask-about-a-photo",
  "folder": "local-ai-assistant/ask-about-a-photo",
  "topic": "Local AI Assistant",
  "title": "Ask About a Photo",
  "intro": "In this mini project I sent one photo of myself to two local AI models and asked them about it.",
  "one": "Asks two local AI models about one photo.",
  "how": [
   "It first checks that the local AI is running, and exits with a hint if it is not.",
   "It takes one photo of me holding a notebook.",
   "It asks two built-in questions: describe the photo in one sentence, and whether the person is smiling.",
   "Every model (moondream and qwen2.5vl:3b) answers every question, and the program times each answer.",
   "With the --question option I can ask my own question, which goes to qwen2.5vl:3b."
  ],
  "result": "Both models run on the Pi with Ollama in Docker. For \"Describe this photo in one sentence\", moondream took 56.5 s and gave a garbled answer that misread the notebook title, while qwen2.5vl:3b took 259.4 s and said: A person is holding a notebook with the title PSAT & SAT Prep on it. For \"Is the person smiling?\", moondream gave an empty answer in 1.1 s and qwen2.5vl:3b answered No in 1.5 s. On my own question, What is written on the notebook?, qwen2.5vl:3b read PSAT & SAT Prep correctly but got the name on it wrong.",
  "media": "media/ask-about-a-photo.jpg",
  "video": false,
  "run": "python ask-about-a-photo/code/main.py",
  "thumb": "local-ai-assistant/ask-about-a-photo/images/asked_about.png"
 },
 {
  "id": "captions-and-hashtags",
  "folder": "local-ai-assistant/captions-and-hashtags",
  "topic": "Local AI Assistant",
  "title": "Captions and Hashtags",
  "intro": "In this mini project I had a local AI write a caption and hashtags for a photo booth picture, and drew them under the photo.",
  "one": "Writes a caption and hashtags under a photo.",
  "how": [
   "It takes one photo from the booth.",
   "It asks the AI for a JSON answer with one short friendly caption and 3 fitting hashtags.",
   "If the answer is not usable, it falls back to a default caption so the booth never breaks.",
   "It keeps only plain letters in the caption and adds the # if the AI forgets it.",
   "It draws the caption and the hashtags in a white band under the photo, shrinking long captions until they fit."
  ],
  "result": "I used a photo of me smiling. The caption was \"Smiling through the window, enjoying the view!\" and the hashtags were #windowview #smile #daylight. There is no window; the caption invented it.",
  "media": "media/captions-and-hashtags.jpg",
  "video": false,
  "run": "python captions-and-hashtags/code/main.py",
  "thumb": "local-ai-assistant/captions-and-hashtags/images/captioned.png"
 },
 {
  "id": "mcp-server",
  "folder": "local-ai-assistant/mcp-server",
  "topic": "Local AI Assistant",
  "title": "MCP Server",
  "intro": "I built a small MCP server that turns a photo booth into three tools an AI can call, and tested it by calling those tools over HTTP.",
  "one": "Offers a photo booth as three tools an AI can call.",
  "how": [
   "The server keeps one booth state: the background and how many photos were taken.",
   "Each tool is a normal Python function, and the text under the def line is what an AI reads about it.",
   "The set_background tool changes the background to beach, space, city or none.",
   "The take_photo tool adds one photo, and the booth_status tool reports the current settings.",
   "In a test, the program runs the server in the background and acts as its own client."
  ],
  "result": "The server offers all three tools. The test calls each one over HTTP, and the booth answers correctly every time: the background changes to space, one photo is taken, and the status reports both.",
  "media": null,
  "video": false,
  "run": "python mcp-server/code/main.py --test",
  "thumb": null
 },
 {
  "id": "text-command-assistant",
  "folder": "local-ai-assistant/text-command-assistant",
  "topic": "Local AI Assistant",
  "title": "Text Command Assistant",
  "intro": "In this mini project I had a local AI run the photo booth for me: I say what I want in plain words, and it picks the right booth functions.",
  "one": "Runs booth tools from plain requests.",
  "how": [
   "I give the AI three tools: set the background, set a colour filter, and take a photo.",
   "Each tool is a plain Python function that changes the booth settings, and the AI only calls tools we know.",
   "It sends one request to the AI, which answers with the tool calls it wants.",
   "The program runs those calls, one after another, and prints what each one did."
  ],
  "result": "I ran three built-in requests with the qwen2.5:3b model on the Pi in Ollama. The second request did not ask for a photo, but the AI took one anyway. The tools only change the booth settings; the saved picture itself is not altered. The background and filter choices matched all three requests.",
  "media": null,
  "video": false,
  "run": "python text-command-assistant/code/main.py",
  "thumb": null
 },
 {
  "id": "booth-state-logic",
  "folder": "ai-photo-booth/booth-state-logic",
  "topic": "AI Photo Booth",
  "title": "Booth State Logic",
  "intro": "I walked a made-up visitor through the photo booth one second at a time and printed every moment when the booth changed state.",
  "one": "Follows one visit through the booth's states.",
  "how": [
   "One visit is one line per second that says whether a person moves, stands, shows a gesture or presses a button.",
   "The booth brain reads each line and picks the next state and the action.",
   "The booth starts in IDLE and moves to READY when it senses someone.",
   "A thumbs up gesture starts a countdown, and after the countdown the booth takes a photo.",
   "When nobody is there for a while, the booth goes back to IDLE and shows the attract screen.",
   "Only the seconds where something changes get printed."
  ],
  "result": "The visit lasts 40 seconds. The booth senses the visitor, takes one photo after the countdown, and returns to IDLE after the visitor leaves.",
  "media": null,
  "video": false,
  "run": "python booth-state-logic/code/main.py --test",
  "thumb": null
 },
 {
  "id": "booth-statistics",
  "folder": "ai-photo-booth/booth-statistics",
  "topic": "AI Photo Booth",
  "title": "Booth Statistics",
  "intro": "In this mini project I had the booth count people and photos, and publish those stats over MQTT so any program can listen in.",
  "one": "Publishes booth counts over MQTT.",
  "how": [
   "It connects to an MQTT broker, the post office for messages.",
   "It watches the booth video and counts faces with a small face detector.",
   "It counts how many times the take photo button is pressed.",
   "Every 30 pictures (2 seconds), it publishes the people count, photo count and time as JSON on the booth/stats topic.",
   "It is also subscribed to that topic, so it can see its own messages come back."
  ],
  "result": "I ran it on a recording of me, 450 pictures in test mode. A Mosquitto broker ran in Docker on the Pi, reachable only from the Pi itself. In test mode the program presses the take photo button on its own, so the photo count is not from real presses. All 15 published messages came back to itself.",
  "media": null,
  "video": false,
  "run": "python booth-statistics/code/main.py",
  "thumb": null
 },
 {
  "id": "model-quantization",
  "folder": "ai-photo-booth/model-quantization",
  "topic": "AI Photo Booth",
  "title": "Model Quantization",
  "intro": "I exported a small image classifier to ONNX, made an 8-bit copy of it, and compared the two on size, speed and answers.",
  "one": "Makes an image classifier about four times smaller.",
  "how": [
   "The classifier starts as a normal PyTorch model and is exported to ONNX format.",
   "A second copy is quantized to 8-bit, so every weight is stored as a smaller number.",
   "Each photo is resized to 224 x 224 and turned into the numbers the model expects.",
   "Both models look at the same photos. My results below are from four example photos that are not in this repo.",
   "The program times each model and compares its best guess with the original's."
  ],
  "result": "| Model | Size | Time per photo | |---|---|---| | yolo11n-cls.onnx | 11.3 MB | 9.3 ms | | yolo11n-cls-int8.onnx | 3.0 MB | 8.8 ms | The 8-bit copy is about four times smaller and just as fast. On all four photos the small model kept the original's answer in its top 5, and on three photos the best guess was exactly the same.",
  "media": null,
  "video": false,
  "run": "python model-quantization/code/main.py --test",
  "thumb": null
 },
 {
  "id": "onnx-export",
  "folder": "ai-photo-booth/onnx-export",
  "topic": "AI Photo Booth",
  "title": "ONNX Export",
  "intro": "I converted a small pose neural network to the ONNX format, and checked that it gives the same answers as scikit-learn but runs much faster.",
  "one": "Runs a pose model in a faster engine.",
  "how": [
   "The network is trained on 200 saved poses, where each pose is 12 numbers.",
   "One example input is shown to the converter so it knows the shape of the data.",
   "The model is saved as a single file, `models/poses.onnx`.",
   "Like a real photo booth, both engines predict one pose at a time, and 200 single predictions are timed with each.",
   "The exported model's answers are compared with scikit-learn's for every example."
  ],
  "result": "The exported model gives exactly the same answers as the original on all 200 poses, and a single prediction takes about 0.02 ms with ONNX Runtime instead of about 0.26 ms with scikit-learn. The whole model file is only 3.3 KB.",
  "media": null,
  "video": false,
  "run": "python onnx-export/code/main.py --test",
  "thumb": null
 },
 {
  "id": "qr-code-gallery",
  "folder": "ai-photo-booth/qr-code-gallery",
  "topic": "AI Photo Booth",
  "title": "QR Code Gallery",
  "intro": "I made a small web page that shows the photos on the Pi, each with a QR code you can scan to get your photo.",
  "one": "Shows photos with a QR code to download each one.",
  "how": [
   "The program starts a small web server on the Pi.",
   "It reads the photo folder and shows up to 20 photos, newest first.",
   "For every photo it makes a QR code that holds the address of that photo's page.",
   "Each row shows the photo, its QR code, and a delete link.",
   "Scanning the code on a phone opens the photo in a browser, ready to save."
  ],
  "result": "The test run put the three example photos that came with the project (not in this repo) into the gallery. When the program reads one QR code back, it gives the web address of the newest photo, so the code works.",
  "media": null,
  "video": false,
  "run": "python qr-code-gallery/code/main.py",
  "thumb": null
 },
 {
  "id": "reliability-testing",
  "folder": "ai-photo-booth/reliability-testing",
  "topic": "AI Photo Booth",
  "title": "Reliability Testing",
  "intro": "I ran 100 random but repeatable visits through the photo booth and checked that it never broke its rules.",
  "one": "Checks the booth's rules over 100 random visits.",
  "how": [
   "Each visit is random seconds of a person arriving, moving, showing a gesture or pressing a button.",
   "A fixed seed makes the same 100 visits run every time.",
   "After the random part, 30 seconds pass with nobody there.",
   "The test checks that every photo happens only after a full countdown and that two photos never land in the same second.",
   "It also checks that the booth returns to IDLE after everybody leaves."
  ],
  "result": "All 100 visits followed the rules. The booth took 356 photos and never broke a rule in any visit.",
  "media": null,
  "video": false,
  "run": "python reliability-testing/code/main.py --test",
  "thumb": null
 },
 {
  "id": "speed-vs-picture-size",
  "folder": "ai-photo-booth/speed-vs-picture-size",
  "topic": "AI Photo Booth",
  "title": "Speed Against Picture Size",
  "intro": "I timed an object detector on the same street photo at four sizes, to see what I give up for speed.",
  "one": "Times a detector at four picture sizes.",
  "how": [
   "The YOLO11n model looks for objects in a street photo that came with the project.",
   "The photo is processed at sizes 160, 320, 480 and 640.",
   "Each size gets one warm-up run, then ten timed runs, and the fastest one is kept.",
   "The program counts how many people were found at each size."
  ],
  "result": "| Size | Time per Picture | Pictures per Second | People Found | |---|---|---|---| | 160 | 32 ms | 31.4 | 3 | | 320 | 88 ms | 11.4 | 4 | | 480 | 183 ms | 5.5 | 3 | | 640 | 297 ms | 3.4 | 4 | Size 320 found as many people as size 640 and was more than three times faster.",
  "media": null,
  "video": false,
  "run": "python speed-vs-picture-size/code/main.py --source your_clip.mp4 --test",
  "thumb": null
 }
];
