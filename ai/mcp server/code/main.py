"""
MCP Server
"""
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(PROJECT)))      # camera_utils.py is at the repo root
import threading
import time

from mcp.server.mcpserver import MCPServer    # the official MCP Python SDK

import camera_utils as ev  # noqa: E402

ev.HERE = PROJECT                             # read and write this mini project's own data
os.chdir(PROJECT)

# STEP 1: start; the booth's state
ev.start("Booth MCP server")
booth = {"background": "none", "photos": 0}


# STEP 2: the tools. The text under the def line is what the AI reads about each tool
def set_background(name):
    """Change the photo booth background: beach, space, city or none."""
    if name not in ["beach", "space", "city", "none"]:
        return f"unknown background {name}"
    booth["background"] = name
    return f"background is now {name}"


def take_photo():
    """Take a photo with the current background."""
    booth["photos"] = booth["photos"] + 1
    return f"photo {booth['photos']} taken (background {booth['background']})"


def booth_status():
    """Report the booth's settings."""
    return f"background {booth['background']}, photos {booth['photos']}"


# STEP 3: the server, with our three tools added to it
server = MCPServer("photo-booth")
server.add_tool(set_background)
server.add_tool(take_photo)
server.add_tool(booth_status)

# STEP 4: run it. In a test: run it in the background, then be our own client
if not ev.is_test():
    server.run("streamable-http", host="0.0.0.0", port=8765)
else:
    settings = {"transport": "streamable-http", "host": "127.0.0.1", "port": 8765}
    threading.Thread(target=server.run, kwargs=settings, daemon=True).start()
    time.sleep(3)
    url = "http://127.0.0.1:8765/mcp"
    print("tools offered:", ev.mcp_call(url))
    print(ev.mcp_call(url, "set_background", {"name": "space"}))
    print(ev.mcp_call(url, "take_photo"))
    print(ev.mcp_call(url, "booth_status"))
