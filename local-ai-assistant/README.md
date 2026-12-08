# Local AI Assistant on a Raspberry Pi

These mini projects use AI that runs on a Raspberry Pi itself.

## Mini Projects

| Mini Project | What It Does |
|---|---|
| [MCP Server](mcp-server) | Offers a photo booth as three tools an AI can call. |
| [Ask About a Photo](ask-about-a-photo) | Asks two local AI models about one photo. |
| [Captions and Hashtags](captions-and-hashtags) | Writes a caption and hashtags under a photo. |
| [Text Command Assistant](text-command-assistant) | Runs booth tools from plain requests. |

## Highlights

![The AI caption drawn under a photo](captions-and-hashtags/images/captioned.png)

## Running Them

Start the camera server first and leave it running:

```bash
sudo apt install python3-picamera2 python3-flask python3-opencv python3-httpx
CAMERA_PROFILE=indoor python3 camera/app.py
```

Each mini project then has its own run command in its README. I ran these on a
Raspberry Pi 5 inside Docker with Python 3.11. The apt command above has not been
tried on its own yet.
