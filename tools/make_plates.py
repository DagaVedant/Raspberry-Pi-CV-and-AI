"""Render result plates for projects missing media."""

from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "tools" / "site_data.json"
OUT_DIR = ROOT / "site" / "media"

IDS = [
    "frame-rate",
    "streaming-bandwidth",
    "candy-counter",
    "document-scanner",
    "line-crossing-counter",
    "shape-naming-game",
    "speed-vs-picture-size",
    "text-command-assistant",
    "confusion-matrix",
    "decision-tree-classifier",
    "knn-pose-classifier",
    "new-person-testing",
    "pose-data-collection",
    "mcp-server",
    "model-quantization",
    "onnx-export",
    "booth-state-logic",
    "booth-statistics",
    "qr-code-gallery",
    "reliability-testing",
]

MAX_LINES = 9
MAX_CHARS = 58
W, H = 1200, 1500
MARGIN = 72
BG = (0x1C, 0x1A, 0x17)
BORDER = (0x3A, 0x36, 0x2F)
TITLE_COLOR = (0xEF, 0xEC, 0xE6)
BODY_COLOR = (0xD3, 0xCF, 0xC4)
ACCENT = (0xFF, 0x5A, 0x36)

TITLE_FONTS = (
    r"C:/Windows/Fonts/arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
)
MONO_FONTS = (
    r"C:/Windows/Fonts/consola.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf",
    "/System/Library/Fonts/Menlo.ttc",
)


def load_font(paths: tuple[str, ...], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in paths:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


TITLE_FONT = load_font(TITLE_FONTS, 64)


def to_ascii(text: str) -> str:
    return text.encode("ascii", "replace").decode("ascii")


def truncate(line: str) -> str:
    if len(line) <= MAX_CHARS:
        return line
    return line[: MAX_CHARS - 3] + "..."


def result_section(readme: str) -> str:
    m = re.search(r"^## [Rr]esults?\s*$", readme, re.M)
    if not m:
        raise ValueError("no Result heading")
    start = m.end()
    m2 = re.search(r"^## ", readme[start:], re.M)
    end = start + m2.start() if m2 else len(readme)
    return readme[start:end].strip("\n")


def parse_table_rows(block: str) -> list[list[str]] | None:
    rows: list[list[str]] = []
    for raw in block.strip().splitlines():
        line = raw.strip()
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells):
            continue
        rows.append(cells)
    return rows or None


def format_table(rows: list[list[str]]) -> list[str]:
    width = max(len(r) for r in rows)
    norm = [r + [""] * (width - len(r)) for r in rows]
    col_w = [max(len(r[i]) for r in norm) for i in range(width)]
    lines = []
    for r in norm:
        parts = [r[i].ljust(col_w[i]) for i in range(width)]
        lines.append(truncate("  ".join(parts).rstrip()))
    return lines


def extract_code_block(section: str) -> str | None:
    m = re.search(r"```(?:\w+)?\n(.*?)```", section, re.S)
    return m.group(1).strip("\n") if m else None


def extract_table_block(section: str) -> str | None:
    lines = section.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.strip().startswith("|"):
            start = i
            break
    if start is None:
        return None
    end = start
    while end < len(lines) and lines[end].strip().startswith("|"):
        end += 1
    return "\n".join(lines[start:end])


def first_block_pos(section: str) -> tuple[str, int] | None:
    code = re.search(r"```(?:\w+)?\n.*?```", section, re.S)
    table = None
    for m in re.finditer(r"(?m)^\|.+$", section):
        table = m
        break
    candidates: list[tuple[str, int]] = []
    if code:
        candidates.append(("code", code.start()))
    if table:
        candidates.append(("table", table.start()))
    if not candidates:
        return None
    candidates.sort(key=lambda x: x[1])
    return candidates[0]


def wrap_prose(text: str) -> list[str]:
    words = text.split()
    if not words:
        return []
    lines: list[str] = []
    cur = words[0]
    for w in words[1:]:
        trial = f"{cur} {w}"
        if len(trial) <= MAX_CHARS:
            cur = trial
        else:
            lines.append(truncate(cur))
            cur = w
    lines.append(truncate(cur))
    return lines


def result_lines(section: str) -> list[str]:
    kind = first_block_pos(section)
    lines: list[str] = []
    if kind and kind[0] == "code":
        block = extract_code_block(section) or ""
        for raw in block.splitlines():
            if raw.strip() == "":
                continue
            lines.append(truncate(to_ascii(raw.rstrip())))
            if len(lines) >= MAX_LINES:
                break
        return lines
    if kind and kind[0] == "table":
        block = extract_table_block(section) or ""
        rows = parse_table_rows(block)
        if rows:
            return format_table([[to_ascii(c) for c in r] for r in rows])[:MAX_LINES]

    # Prose fallback: paragraphs joined, wrapped to 58.
    paras: list[str] = []
    buf: list[str] = []
    for raw in section.splitlines():
        if raw.strip().startswith("```") or raw.strip().startswith("|"):
            break
        if not raw.strip():
            if buf:
                paras.append(" ".join(buf))
                buf = []
            continue
        buf.append(raw.strip())
    if buf:
        paras.append(" ".join(buf))
    for para in paras:
        for line in wrap_prose(to_ascii(para)):
            lines.append(line)
            if len(lines) >= MAX_LINES:
                return lines
    return lines[:MAX_LINES]


def text_width(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> float:
    return draw.textlength(text, font=font)


def fit_line(
    draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: float
) -> str:
    if text_width(draw, text, font) <= max_w:
        return text
    ell = "..."
    if text_width(draw, ell, font) > max_w:
        return ""
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if text_width(draw, text[:mid] + ell, font) <= max_w:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo] + ell


def pick_body_font(
    draw: ImageDraw.ImageDraw, lines: list[str], max_w: float
) -> tuple[ImageFont.FreeTypeFont, int]:
    for size in range(44, 29, -1):
        font = load_font(MONO_FONTS, size)
        if all(text_width(draw, line, font) <= max_w for line in lines):
            return font, size
    return load_font(MONO_FONTS, 30), 30


def render_plate(title: str, body: list[str], dest: Path) -> None:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W - 1, H - 1], outline=BORDER, width=2)

    # Content stays in the top 70%; bottom 30% left empty for card title overlay.
    y_limit = int(H * 0.70)

    x = MARGIN
    max_w = float(W - 2 * MARGIN)
    t = to_ascii(title)
    t = fit_line(draw, t, TITLE_FONT, max_w)
    draw.text((x, MARGIN), t, font=TITLE_FONT, fill=TITLE_COLOR)
    bbox = draw.textbbox((x, MARGIN), t, font=TITLE_FONT)
    line_y = bbox[3] + 16
    draw.rectangle([x, line_y, x + 112, line_y + 4], fill=ACCENT)

    body_font, size = pick_body_font(draw, body, max_w)
    y = line_y + 4 + 28
    step = int(round(size * 1.45))
    for line in body:
        if y + step > y_limit:
            break
        fitted = fit_line(draw, line, body_font, max_w)
        draw.text((x, y), fitted, font=body_font, fill=BODY_COLOR)
        y += step

    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest, "JPEG", quality=88, optimize=True)


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    by_id = {item["id"]: item for item in data}
    for pid in IDS:
        item = by_id[pid]
        folder = ROOT / item["folder"]
        readme = (folder / "README.md").read_text(encoding="utf-8")
        section = result_section(readme)
        lines = result_lines(section)
        if not lines:
            raise RuntimeError(f"no result lines for {pid}")
        out = OUT_DIR / f"{pid}.jpg"
        render_plate(item["title"], lines, out)
        item["media"] = f"media/{pid}.jpg"
        print(f"{pid}: {len(lines)} lines -> {out.relative_to(ROOT)}")
    DATA.write_text(
        json.dumps(data, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
