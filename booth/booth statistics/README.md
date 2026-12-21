# Booth Statistics

In this mini project I had the booth count people and photos, and publish those stats over MQTT so any program can listen in.

## How It Works

- It connects to an MQTT broker, the post office for messages.
- It watches the booth video and counts faces with a small face detector.
- It counts how many times the take photo button is pressed.
- Every 30 pictures (2 seconds), it publishes the people count, photo count and time as JSON on the booth/stats topic.
- It is also subscribed to that topic, so it can see its own messages come back.

## Result

I ran it on a recording of me, 450 pictures in test mode. A Mosquitto broker ran in Docker on the Pi, reachable only from the Pi itself. In test mode the program presses the take photo button on its own, so the photo count is not from real presses.

```
published and received 15 messages
the last one: {"people": 1, "photos": 12, "time": 30.0}
```

All 15 published messages came back to itself.

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README. A Mosquitto broker must also be running on port 1883, for example:

```bash
docker run -d -p 127.0.0.1:1883:1883 eclipse-mosquitto:2 mosquitto -c /mosquitto-no-auth.conf
```

Then:

```bash
pip install -r requirements.txt
python3 "booth/booth statistics/code/main.py"
```
