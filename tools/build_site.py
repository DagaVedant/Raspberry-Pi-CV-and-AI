"""Builds the static site in site/ from projects.json and TEXTBOOK.md.

    python tools/build_site.py

Writes site/index.html, site/<theme>/index.html for each theme,
site/textbook/index.html, site/404.html, site/robots.txt and site/sitemap.xml.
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
SITE_BASE = "/Raspberry-Pi-CV-and-AI/"
SITE_URL = "https://dagavedant.github.io" + SITE_BASE
DATA = json.load(open(os.path.join(ROOT, "projects.json"), encoding="utf8"))

THEMES = [
    # key, name, tagline, summary
    ("filters", "Filters", "Change how the picture looks.",
     "Cartoons, a cloak that hides itself, face stickers, a billboard and time-lapse. The most fun to run first."),
    ("measure", "Measure", "Measure what the camera sees.",
     "Brightness, focus, noise and frame rate measured instead of guessed, plus counters and a document scanner."),
    ("automate", "Automate", "Let the camera decide.",
     "A smile or a hand sign takes the photo, dark pictures fix themselves and a local AI picks the filter."),
    ("ai", "AI", "Teach it, then test it.",
     "Collect pose data, train and compare models, ask a local AI about a photo, then make a model smaller and faster."),
    ("booth", "Booth", "The finished photo booth.",
     "The pieces that keep a booth working: its states, a QR gallery, statistics and a reliability test."),
]
T = {t[0]: t for t in THEMES}
BY = {t[0]: [p for p in DATA if p["theme"] == t[0]] for t in THEMES}


def page_url(base, key):
    return f"{base}{key}/"


def project_url(folder):
    return REPO + "/tree/main/" + urllib.parse.quote(folder)


def nav(base, current):
    links = "".join(
        f'<a href="{page_url(base, t[0])}"{" aria-current=page" if current == t[0] else ""}>{t[1]}</a>'
        for t in THEMES)
    tb = f'<a href="{base}textbook/"{" aria-current=page" if current == "textbook" else ""}>Textbook</a>'
    return (f'<a class="skip" href="#main">Skip to content</a>\n'
            f'<nav class="nav" id="top" aria-label="Site"><div class="in">'
            f'<a class="brand" href="{base or "./"}" aria-label="Pi Computer Vision and AI home">'
            f'<img src="{base}media/pi-logo.svg" alt="" width="40" height="40"></a>'
            f'{links}{tb}<a class="gh" href="{REPO}">GitHub</a></div></nav>')


def head(title, desc, base, extra="", path="", index=True):
    url = SITE_URL + path
    if index:
        meta = (
            f'<link rel="canonical" href="{e(url)}">\n'
            '<meta property="og:type" content="website">\n'
            '<meta property="og:site_name" content="Pi Computer Vision and AI">\n'
            f'<meta property="og:title" content="{e(title)}">\n'
            f'<meta property="og:description" content="{e(desc)}">\n'
            f'<meta property="og:url" content="{e(url)}">\n'
            f'<meta property="og:image" content="{e(SITE_URL + "media/og-image.jpg")}">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
        )
    else:
        meta = '<meta name="robots" content="noindex">\n'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{meta}<link rel="icon" href="{base}favicon.ico" sizes="32x32">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}style.css?v=4">
{extra}</head>
<body class="no-js">
"""


def tail(base, extra=""):
    return f'<script src="{base}app.js?v=4"></script>\n{extra}</body>\n</html>\n'


def home_strip(key, base=""):
    with_media = [p for p in BY[key] if p.get("media")][:6]
    figs = []
    for i, p in enumerate(with_media):
        figs.append(
            f'<span class="strip-shot" style="--i:{i}">'
            f'<img src="{base}{e(p["media"])}" alt="" loading="lazy">'
            f"</span>"
        )
    return "".join(figs)


def home():
    rows = []
    for i, (key, name, tag, summ) in enumerate(THEMES):
        n = len(BY[key])
        delay = min(i * 60, 240)
        rows.append(f"""  <a class="theme-row rv" href="{key}/" style="--d:{delay}ms">
    <div class="theme-row-head">
      <h2>{e(name)}</h2>
      <span class="frames">{n}</span>
    </div>
    <div class="strip" aria-hidden="true">{home_strip(key)}</div>
  </a>""")
    return (head("Pi Computer Vision and AI",
                 "64 mini projects on a Raspberry Pi 5, in five themes: filters, measuring, automation, AI and a photo booth.",
                 "",
                 '<script type="importmap">{"imports":{"three":"./vendor/three.module.min.js"}}</script>\n')
            + nav("", "home") + f"""
<main id="main">
<section class="hero" id="hero" aria-label="Introduction">
  <div class="hero-track">
    <div class="hero-stage">
      <canvas id="hero-canvas" class="hero-canvas" aria-hidden="true"></canvas>
      <div class="hero-overlay">
        <h1>PI COMPUTER VISION AND AI</h1>
        <p class="hero-link"><a href="#themes">See the themes</a></p>
      </div>
    </div>
  </div>
</section>

<section class="themes" id="themes" aria-label="Themes">
{chr(10).join(rows)}
</section>

<section class="band" id="run" aria-label="Run it">
  <h2 class="rv">Run any project from one menu.</h2>
  <pre class="cmd rv" style="--d:120ms"><code><span class="dot" aria-hidden="true"></span>python3 launcher.py</code></pre>
</section>
</main>

""" + tail("", '<script type="module" src="hero.js"></script>\n'))


def card(p, base):
    one = p.get("one") or p["intro"]
    shot = f'<img src="{e(base + p["media"])}" alt="" loading="lazy">' if p.get("media") else ""
    return (f'<div class="cell"><a class="gt" href="{e(project_url(p["folder"]))}">'
            f'<div class="th-media">{shot}</div>'
            f'<h2>{e(p["title"])}</h2>'
            f'<p>{e(one)}</p>'
            f'</a></div>')


def theme_switcher(base, current):
    items = []
    for t in THEMES:
        if current == t[0]:
            items.append(f'<span class="current" aria-current="page">{t[1]}</span>')
        else:
            items.append(f'<a href="{page_url(base, t[0])}">{t[1]}</a>')
    return f'<nav class="switcher" aria-label="Themes">{"".join(items)}</nav>'


def theme_page(key):
    _, name, tag, summ = T[key]
    ps = BY[key]
    return (head(f"{name} - Pi Computer Vision and AI", f"{tag} {summ}", "../", path=f"{key}/")
            + nav("../", key) + f"""
<header class="theme-head">
  <h1 class="sr-only">{e(name)} projects</h1>
  {theme_switcher("../", key)}
</header>

<main id="main">
<section class="all" id="projects">
  <div class="grid" id="grid">
{chr(10).join(card(p, "../") for p in ps)}
  </div>
</section>
</main>

""" + tail("../"))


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
        if folder.startswith("apps/"):  # a combined app, not one of the 64 mini projects
            proj = {"title": "Photo booth app", "folder": folder}
        assert not folder or proj, folder
        cur["items"].append((c[0], c[1], proj))
    html = []
    for p in parts:
        built = sum(1 for _, _, pr in p["items"] if pr)
        rows = "".join(
            f'<li><span class="n">{e(n)}</span><span>{e(name)}</span>'
            + (f'<a class="go" href="{e(project_url(pr["folder"]))}">{e(pr["title"])}</a>' if pr else '<span class="no">Not built</span>')
            + "</li>"
            for n, name, pr in p["items"])
        html.append(
            f'<details class="part"><summary><span>{e(p["part"])}</span>'
            f'<em>{built} of {len(p["items"])} built</em></summary><ul>{rows}</ul></details>')
    return (head("Textbook labs - Pi Computer Vision and AI",
                 "Every lab in the textbook See, Think, Learn AI, with the mini project built from it.",
                 "../", path="textbook/")
            + nav("../", "textbook") + f"""
<header class="theme-head">
  <h1 class="rv page-title" style="--d:60ms">Built from the textbook labs.</h1>
</header>
<main id="main"><section class="tb" aria-label="Labs">
{chr(10).join(html)}
</section></main>

""" + tail("../"))


def not_found():
    return (head("Page not found - Pi Computer Vision and AI",
                 "The page you asked for is not on this site.",
                 SITE_BASE, path="", index=False)
            + nav(SITE_BASE, None) + f"""
<main id="main">
<section class="all not-found" aria-label="Page not found">
  <p class="code">404</p>
  <h1>Page not found.</h1>
  <p>That page is not here. Pick a theme from the menu above, or go to the <a href="{SITE_BASE}">home page</a>.</p>
</section>
</main>

""" + tail(SITE_BASE))


def robots():
    return f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n"


def sitemap():
    paths = [""] + [f"{t[0]}/" for t in THEMES] + ["textbook/"]
    urls = "\n".join(f"  <url><loc>{e(SITE_URL + p)}</loc></url>" for p in paths)
    return ("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            "<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
            f"{urls}\n</urlset>\n")


def write(path, text):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf8", newline="\n").write(text)


if __name__ == "__main__":
    assert sum(len(v) for v in BY.values()) == 64
    # Cards render a still <img>; video files belong in the project pages, not card media.
    assert not any(p.get("media", "").lower().endswith((".mp4", ".webm")) for p in DATA)
    write("index.html", home())
    for t in THEMES:
        write(f"{t[0]}/index.html", theme_page(t[0]))
    write("textbook/index.html", textbook())
    write("404.html", not_found())
    write("robots.txt", robots())
    write("sitemap.xml", sitemap())
    print("built", 3 + len(THEMES), "pages, robots.txt and sitemap.xml")
