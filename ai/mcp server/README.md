# MCP Server

I built a small MCP server that turns a photo booth into three tools an AI can
call, and tested it by calling those tools over HTTP.

## How It Works

- The server keeps one booth state: the background and how many photos were taken.
- Each tool is a normal Python function, and the text under the def line is what an AI reads about it.
- The set_background tool changes the background to beach, space, city or none.
- The take_photo tool adds one photo, and the booth_status tool reports the current settings.
- In a test, the program runs the server in the background and acts as its own client.

## Result

```
tools offered: ['set_background', 'take_photo', 'booth_status']
background is now space
photo 1 taken (background space)
background space, photos 1
```

The server offers all three tools. The test calls each one over HTTP, and the
booth answers correctly every time: the background changes to space, one photo
is taken, and the status reports both.

## How to Run

From the repo folder, with Python 3.11:

```bash
pip install -r requirements.txt
python3 "ai/mcp server/code/main.py" --test
```
