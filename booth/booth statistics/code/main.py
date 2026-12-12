"""
Booth Statistics
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import json
import os

import paho.mqtt.client as mqtt

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; connect to the broker (the post office for messages)
ev.start("MQTT stats")
received = []


def on_message(client, userdata, message):
    received.append(message.payload.decode())


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
try:
    client.connect(os.environ.get("MQTT_HOST", "localhost"), 1883)
except OSError:
    print("no MQTT broker: start a Mosquitto broker on port 1883 first")
    raise SystemExit

# STEP 2: subscribe to our own topic, so we can see the messages arrive
client.subscribe("booth/stats")
client.loop_start()
photos = 0

for frame in ev.frames(test="booth"):
    if ev.button("take photo"):
        photos = photos + 1
    # STEP 3: every 30 pictures (2 seconds), publish the stats as JSON
    if ev.now() > 0 and int(ev.now() * 15) % 30 == 0:
        faces = len(ev.find_faces(frame))
        client.publish("booth/stats", json.dumps({"people": faces, "photos": photos, "time": round(ev.now(), 1)}))
    ev.show(frame, "booth")

# STEP 4: what came back?
client.loop_stop()
print(f"published and received {len(received)} messages")
if len(received) > 0:
    print("the last one:", received[-1])
