"""Builds the static site in site/ from tools/site_data.json and TEXTBOOK.md.

    python tools/build_site.py

Pages: site/index.html, site/<theme>/index.html for each theme, site/textbook/index.html.
Cards link to each mini project's folder on GitHub, so there is no pop-up.
"""
import json
import os
import re
import urllib.parse
from html import escape as e

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "https://github.com/DagaVedant/pi-computer-vision-and-ai"
DATA = json.load(open(os.path.join(ROOT, "tools", "site_data.json"), encoding="utf8"))

THEMES = [
    # key, name, colour class, tagline, summary, home image
    ("filters", "Filters", "c-black", "Change how the picture looks.",
     "Cartoons, a cloak that hides itself, face stickers, a billboard and time-lapse. The most fun to run first.",
     "media/color-pop.jpg", "The book and cup on a desk in grey, only the yellow in colour"),
    ("measure", "Measure", "c-sky", "Measure what the camera sees.",
     "Brightness, focus, noise and frame rate measured instead of guessed, plus counters and a document scanner.",
     "media/night-mode.jpg", "A dark desk scene, plain brightening beside night mode"),
    ("automate", "Automate", "c-peach", "Let the camera decide.",
     "A smile or a hand sign takes the photo, dark pictures fix themselves and a local AI picks the filter.",
     "media/low-light-boost.jpg", "A dark picture next to the boosted version"),
    ("ai", "AI", "c-lilac", "Teach it, then test it.",
     "Collect pose data, train and compare models, ask a local AI about a photo, then make a model smaller and faster.",
     "media/air-digit-recognition.jpg", "A digit drawn in the air in front of the camera"),
    ("booth", "Booth", "c-lemon", "The finished photo booth.",
     "The pieces that keep a booth working: its states, a QR gallery, statistics and a reliability test.",
     "media/booth-brain.jpg", "The photo booth screen with its state shown"),
]
T = {t[0]: t for t in THEMES}
LEVELS = ["Easy", "Medium", "Hard"]
BY = {t[0]: [p for p in DATA if p["theme"] == t[0]] for t in THEMES}
BYID = {p["id"]: p for p in DATA}


def page_url(base, key):
    return f"{base}{key}/"


def nav(base, current):
    links = "".join(
        f'<a href="{page_url(base, t[0])}"{" aria-current=page" if current == t[0] else ""}>{t[1]}</a>' for t in THEMES)
    tb = f'<a href="{base}textbook/"{" aria-current=page" if current == "textbook" else ""}>Textbook</a>'
    return (f'<nav class="nav" aria-label="Site"><div class="in"><a class="brand" href="{base or "./"}">Pi Vision</a>'
            f'{links}{tb}<a class="cta" href="{REPO}">GitHub</a></div></nav>')


def footer(base):
    th = "".join(f'<li><a href="{page_url(base, t[0])}">{t[1]}</a></li>' for t in THEMES)
    return f"""<footer><div class="in">
<div class="note"><p>Results come from recordings run on a Raspberry Pi 5. The numbers on each project are copied from its write-up on GitHub.</p></div>
<div class="cols">
<div><h4>Themes</h4><ul>{th}</ul></div>
<div><h4>Learn</h4><ul><li><a href="{base}textbook/">Textbook labs</a></li><li><a href="{REPO}">Source on GitHub</a></li></ul></div>
<div><h4>Run it</h4><ul><li><a href="{base or './'}#run">The launcher</a></li><li><a href="#top">Back to top</a></li></ul></div>
</div>
<div class="base"><p>Copyright &copy; 2026 Vedant.</p></div>
</div></footer>"""


def head(title, desc, base):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{base}style.css">
</head>
<body class="no-js">
"""


def tail(base, extra=""):
    return f'\n<script src="{base}app.js"></script>\n{extra}</body>\n</html>\n'


def counts(key):
    ps = BY[key]
    return {l: sum(1 for p in ps if p["level"] == l) for l in LEVELS}


def home():
    tiles = []
    for i, (key, name, cls, tag, summ, img, alt) in enumerate(THEMES):
        n = len(BY[key])
        wide = " wide" if i == 0 else ""
        tiles.append(f"""  <article class="tile{wide} {cls} rv">
    <h2>{name}.</h2>
    <p class="s">{e(tag)} {e(summ)}</p>
    <div class="links"><a href="{key}/">Explore {n} projects</a></div>
    <div class="shot"><img src="{img}" alt="{e(alt)}"></div>
  </article>""")
    return (head("Pi Computer Vision and AI", "64 mini projects on a Raspberry Pi 5, in five themes: filters, measuring, automation, AI and a photo booth.", "")
            + nav("", "home") + f"""
<header class="hero" id="top">
  <h1 class="rv">Pi Computer <em>Vision</em> and <b>AI.</b></h1>
  <p class="rv" style="--d:120ms">64 mini projects, built one at a time on a Raspberry Pi 5.</p>
  <div class="btns rv" style="--d:240ms">
    <a class="pill" href="#themes">Explore the themes</a>
    <a class="more" href="textbook/">See the textbook map</a>
  </div>
</header>

<main>
<section class="tiles" id="themes" aria-label="Themes">
{chr(10).join(tiles)}
</section>

<section class="band" id="run" aria-label="Run it">
  <h2 class="rv">64 mini projects.<br>Five themes. One Pi.</h2>
  <p class="rv" style="--d:120ms">Each one runs from a single command and shows its picture in a browser, so you can try it, not only read about it. One more command opens a menu that runs any of them.</p>
  <code class="rv" style="--d:200ms">python3 launcher.py</code>
</section>
</main>

""" + footer("") + tail(""))


def card(p, base):
    c = T[p["theme"]][2]
    media = ""
    if p.get("media"):
        m = base + p["media"]
        media = ('<div class="th">' + (f'<video src="{m}#t=0.1" muted loop playsinline preload="metadata" aria-hidden="true"></video>'
                                       if p.get("video") else f'<img src="{m}" alt="" loading="lazy">') + "</div>")
    one = p.get("one") or p["intro"]
    hay = f'{p["title"]} {one} {p["intro"]}'.lower()
    lv = LEVELS.index(p["level"]) + 1
    return (f'<a class="gt {c}" href="{e(p["url"])}" data-level="{p["level"]}" data-hay="{e(hay)}">{media}'
            f'<div class="bd"><span class="lv" data-n="{lv}"><i></i><i></i><i></i><b>{p["level"]}</b></span>'
            f'<h3>{e(p["title"])}</h3><p>{e(one)}</p></div><span class="go" aria-hidden="true">GitHub &#8599;</span></a>')


def theme_page(key):
    _, name, cls, tag, summ, img, alt = T[key]
    ps = BY[key]
    cn = counts(key)
    stats = " &middot; ".join(f"{cn[l]} {l.lower()}" for l in LEVELS if cn[l])
    other = "".join(f'<a href="../{t[0]}/" class="oth {t[2]}"><span>{t[1]}</span><small>{len(BY[t[0]])} projects</small></a>'
                    for t in THEMES if t[0] != key)
    chips = "".join(f'<button type="button" aria-pressed="{str(l == "All").lower()}" data-l="{l}">{l}</button>' for l in ["All"] + LEVELS if l == "All" or cn[l])
    return (head(f"{name} - Pi Computer Vision and AI", f"{tag} {summ}", "../")
            + nav("../", key) + f"""
<header class="phero {cls}" id="top">
  <p class="eyebrow rv">{len(ps)} mini projects</p>
  <h1 class="rv" style="--d:80ms">{e(tag)}</h1>
  <p class="sub rv" style="--d:160ms">{e(summ)}</p>
  <p class="stats rv" style="--d:240ms">{stats}</p>
</header>

<main>
<section class="all" id="projects">
  <h2 class="sr">{name} projects</h2>
  <div class="tools">
    <div class="search">
      <label class="sr" for="q">Search {name} projects</label>
      <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="7" cy="7" r="5"/><path d="M11 11l3.5 3.5"/></svg>
      <input id="q" type="search" placeholder="Search {name.lower() if name != 'AI' else 'AI'} projects" autocomplete="off" spellcheck="false">
      <kbd aria-hidden="true">/</kbd>
    </div>
    <div class="filters" id="filters" role="group" aria-label="Filter by level">{chips}</div>
    <p class="tally" id="count" aria-live="polite">{len(ps)} projects</p>
  </div>
  <div class="grid" id="grid">
{chr(10).join(card(p, "../") for p in ps)}
  </div>
  <p class="empty" id="empty" hidden>No project matches that. <button class="link" type="button" id="clear">Clear search</button></p>
</section>

<section class="more-themes" aria-label="Other themes">
  <h2 class="rv">More to explore.</h2>
  <div class="oths">{other}</div>
</section>
</main>

""" + footer("../") + tail("../"))


def textbook():
    parts, cur = [], None
    for line in open(os.path.join(ROOT, "TEXTBOOK.md"), encoding="utf8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) != 3 or c[0] in ("Lab", "---"):
            continue
        if c[0] == "" and c[1].startswith("**"):
            cur = {"part": c[1].strip("*"), "items": []}
            parts.append(cur)
            continue
        m = re.search(r"\]\(([^)]+)\)", c[2])
        folder = urllib.parse.unquote(m.group(1)) if m else ""
        proj = next((p for p in DATA if p["folder"] == folder), None) if folder else None
        if folder.startswith("apps/"):    # a combined app, not one of the 64 mini projects
            proj = {"title": "Photo booth app", "url": REPO + "/tree/main/" + urllib.parse.quote(folder)}
        assert not folder or proj, folder
        cur["items"].append((c[0], c[1], proj))
    html = []
    for p in parts:
        built = sum(1 for _, _, pr in p["items"] if pr)
        rows = "".join(
            f'<li><span class="n">{e(n)}</span><span>{e(name)}</span>'
            + (f'<a class="go" href="{e(pr["url"])}">{e(pr["title"])}</a>' if pr else '<span class="no">Not built</span>') + "</li>"
            for n, name, pr in p["items"])
        html.append(f'<details class="part"><summary><span>{e(p["part"])}</span><em>{built} of {len(p["items"])} built</em></summary><ul>{rows}</ul></details>')
    return (head("Textbook labs - Pi Computer Vision and AI", "Every lab in the textbook See, Think, Learn AI, with the mini project built from it.", "../")
            + nav("../", "textbook") + f"""
<header class="phero c-grey" id="top">
  <p class="eyebrow rv">See, Think, Learn AI</p>
  <h1 class="rv" style="--d:80ms">Built from the textbook labs.</h1>
  <p class="sub rv" style="--d:160ms">Every lab in order. Where I built a mini project from it, the button goes to its folder on GitHub.</p>
</header>
<main><section class="tb" aria-label="Labs">
{chr(10).join(html)}
</section></main>

""" + footer("../") + tail("../"))


def write(path, text):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf8", newline="\n").write(text)


if __name__ == "__main__":
    assert sum(len(v) for v in BY.values()) == 64
    write("index.html", home())
    for t in THEMES:
        write(f"{t[0]}/index.html", theme_page(t[0]))
    write("textbook/index.html", textbook())
    print("built", 2 + len(THEMES), "pages")
