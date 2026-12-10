"""The screen: the answer written as it is said, on the dark board – and the
Moon drawn in its phase, as it looks from here tonight.

Emkay's colours, as teacher-core's board (emkay-voice/design). A board::

    {"title": "Himlen i aften", "place": "Kvistgård",
     "lines": ["Solen gik ned kl. 15.35 …", "…"], "current": "…",
     "drawing": {"kind": "moon", "angle": 19.4, "lit": 3}}
"""
import math
from html import escape
from textwrap import wrap

from ovos_teacher_core.board import ACCENT, BACKGROUND, CARD, DIM, LINE, TEXT

FONT = 'font-family="DejaVu Sans, Arial, sans-serif"'
MOONLIGHT = "#f1ead2"
MOONDARK = "#262f3b"


def moon(cx: float, cy: float, r: float, angle: float) -> str:
    """The Moon as it looks from the northern half of the Earth: growing from
    the right (0° new moon, 90° first quarter, 180° full, 270° last quarter).
    South of the equator svg() mirrors it."""
    a = math.radians(angle % 360)
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{MOONDARK}" stroke="{LINE}" stroke-width="2"/>']
    k = (1 - math.cos(a)) / 2                   # how much is lit
    if k < 0.01:
        return "".join(out)
    if k > 0.99:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{MOONLIGHT}"/>')
        return "".join(out)
    rx = abs(math.cos(a)) * r
    gibbous = math.cos(a) < 0
    if angle % 360 < 180:                       # growing: lit on the right
        edge, term = 1, (1 if gibbous else 0)
    else:                                       # shrinking: lit on the left
        edge, term = 0, (0 if gibbous else 1)
    out.append(f'<path d="M {cx} {cy - r} A {r} {r} 0 0 {edge} {cx} {cy + r} '
               f'A {rx:.2f} {r} 0 0 {term} {cx} {cy - r} Z" fill="{MOONLIGHT}"/>')
    return "".join(out)


def svg(board: dict, width: int = 960, height: int = 600) -> str:
    pad = 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
           f'<rect width="{width}" height="{height}" fill="{BACKGROUND}"/>',
           f'<rect x="16" y="16" width="{width - 32}" height="{height - 32}" rx="28" fill="{CARD}" '
           f'stroke="{LINE}" stroke-width="3"/>']
    drawing = board.get("drawing") or {}
    right = 300 if drawing.get("kind") == "moon" else 0
    y = pad + 56
    title = board.get("title") or ""
    if title:
        size = 56 if len(title) <= 24 else max(34, int(56 * 24 / len(title)))
        out.append(f'<text x="{pad + 20}" y="{y}" {FONT} font-size="{size}" font-weight="bold" '
                   f'fill="{TEXT}">{escape(title)}</text>')
    if board.get("place"):
        y += 36
        out.append(f'<text x="{pad + 22}" y="{y}" {FONT} font-size="26" fill="{DIM}">{escape(board["place"])}</text>')
    y += 22
    out.append(f'<line x1="{pad + 20}" y1="{y}" x2="{width - pad - 20}" y2="{y}" stroke="{LINE}" stroke-width="3"/>')
    if right:
        cx, cy, r = width - pad - right / 2, y + 40 + (height - y - 2 * pad) / 2 - 20, 110
        drawn = moon(cx, cy, r, float(drawing.get("angle", 0)))
        if drawing.get("south"):
            # south of the equator the Moon is seen the other way up: it grows from the left
            drawn = f'<g transform="translate({2 * cx} 0) scale(-1 1)">{drawn}</g>'
        out.append(drawn)
        if drawing.get("label"):
            out.append(f'<text x="{cx}" y="{cy + r + 44}" {FONT} font-size="26" fill="{DIM}" '
                       f'text-anchor="middle">{escape(drawing["label"])}</text>')
    lines = board.get("lines") or []
    current = board.get("current")
    size = 30 if len(" ".join(lines)) < 260 else 25
    chars = int((width - 2 * pad - 40 - right) / (size * 0.55))
    rows = []
    for line in lines:
        for part in wrap(line, chars) or [""]:
            rows.append((part, line == current))
    room = int((height - y - pad - 10) / (size * 1.35))
    for text, now in rows[-room:]:
        y += int(size * 1.35)
        colour = ACCENT if now else DIM
        weight = ' font-weight="bold"' if now else ""
        out.append(f'<text x="{pad + 20}" y="{y}" {FONT} font-size="{size}"{weight} fill="{colour}">'
                   f'{escape(text)}</text>')
    out.append("</svg>")
    return "".join(out)
