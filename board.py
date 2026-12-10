"""The screen: the answer written as it is said, on the dark board – and the
Moon drawn in its phase, as it looks from here tonight.

Emkay's colours, as teacher-core's board (emkay-voice/design). A board::

    {"title": "Himlen i aften", "place": "Kvistgård",
     "lines": ["Solen gik ned kl. 15.35 …", "…"], "current": "…",
     "drawing": {"kind": "moon", "angle": 19.4, "lit": 3}}
"""
import math
from html import escape
from os.path import dirname, join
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


def sky_map(d: dict, cx: float, cy: float, r: float) -> str:
    """The star map (starmap.py's numbers, on a unit disc) drawn in a circle."""
    def p(x, y):
        return cx + x * r, cy + y * r
    # the lines to a star below the horizon stop at the edge
    out = [f'<clipPath id="sky"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
           f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0a1020" stroke="{LINE}" stroke-width="3"/>',
           '<g clip-path="url(#sky)">']
    for alt in (30, 60):                                     # faint rings for 30° and 60° up
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * (90 - alt) / 90:.1f}" fill="none" stroke="#1b2535" '
                   f'stroke-width="1" stroke-dasharray="4 6"/>')
    for x1, y1, x2, y2 in d.get("lines", []):
        (a, b), (c, e) = p(x1, y1), p(x2, y2)
        out.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{e:.1f}" stroke="{ACCENT}" '
                   f'stroke-opacity="0.45" stroke-width="1.6"/>')
    out.append("</g>")
    for x, y, mag in d.get("stars", []):
        a, b = p(x, y)
        size = max(0.7, 3.4 - 0.55 * mag) * r / 270
        out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{size:.2f}" fill="#fff"/>')
    for x, y, text in d.get("labels", []):
        a, b = p(x, y)
        out.append(f'<text x="{a:.1f}" y="{b:.1f}" {FONT} font-size="15" fill="{ACCENT}" fill-opacity="0.9" '
                   f'text-anchor="middle">{escape(text)}</text>')
    for x, y, text in d.get("named", []):
        a, b = p(x, y)
        out.append(f'<text x="{a + 6:.1f}" y="{b - 6:.1f}" {FONT} font-size="13" fill="{DIM}">{escape(text)}</text>')
    if d.get("moon"):
        x, y, angle = d["moon"]
        a, b = p(x, y)
        drawn = moon(round(a, 1), round(b, 1), 11, angle)
        out.append(f'<g transform="translate({2 * a:.1f} 0) scale(-1 1)">{drawn}</g>' if d.get("south") else drawn)
    for x, y, text, colour in d.get("planets", []):
        a, b = p(x, y)
        out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6" fill="{colour}" stroke="#000" stroke-width="1"/>')
        if text:
            out.append(f'<text x="{a + 9:.1f}" y="{b + 5:.1f}" {FONT} font-size="17" font-weight="bold" '
                       f'fill="{colour}">{escape(text)}</text>')
    dirs = d.get("dirs") or {}
    for key, (x, y) in {"n": (0, -1), "e": (-1, 0), "s": (0, 1), "w": (1, 0)}.items():
        if key in dirs:
            a, b = cx + x * (r + 18), cy + y * (r + 18) + 7
            out.append(f'<text x="{a:.1f}" y="{b:.1f}" {FONT} font-size="20" font-weight="bold" fill="{TEXT}" '
                       f'text-anchor="middle">{escape(dirs[key])}</text>')
    return "".join(out)


def map_svg(board: dict, width: int = 960, height: int = 600) -> str:
    """The star map on the left, the title and what is said on the right."""
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
           f'<rect width="{width}" height="{height}" fill="{BACKGROUND}"/>',
           sky_map(board["drawing"], 300, 300, 252)]
    x, y = 590, 70
    title = board.get("title") or ""
    out.append(f'<text x="{x}" y="{y}" {FONT} font-size="38" font-weight="bold" fill="{TEXT}">{escape(title)}</text>')
    if board.get("place"):
        y += 34
        out.append(f'<text x="{x}" y="{y}" {FONT} font-size="22" fill="{DIM}">{escape(board["place"])}</text>')
    y += 16
    current = board.get("current")
    rows = [(part, line == current) for line in board.get("lines") or [] for part in wrap(line, 27) or [""]]
    for part, now in rows[-int((height - y - 20) / 31):]:
        y += 31
        weight = ' font-weight="bold"' if now else ""
        out.append(f'<text x="{x}" y="{y}" {FONT} font-size="22"{weight} '
                   f'fill="{ACCENT if now else DIM}">{escape(part)}</text>')
    out.append("</svg>")
    return "".join(out)


def calm_svg(board: dict, width: int = 960, height: int = 600) -> str:
    """The starry sky over you and nothing else – a calm screen for the evening."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
            f'<rect width="{width}" height="{height}" fill="#000"/>'
            f'{sky_map(board["drawing"], width / 2, height / 2, height / 2 - 12)}</svg>')


def picture(drawing: dict, x: float, y: float, w: float, h: float) -> str:
    """A picture from pictures/ fitted in a box, with its credit under it."""
    import base64
    path = join(dirname(__file__), "pictures", f'{drawing["id"]}.jpg')
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("ascii")
    return (f'<image x="{x}" y="{y}" width="{w}" height="{h - 30}" preserveAspectRatio="xMidYMid meet" '
            f'href="data:image/jpeg;base64,{data}"/>'
            f'<text x="{x + w / 2}" y="{y + h - 6}" {FONT} font-size="18" fill="{DIM}" '
            f'text-anchor="middle">{escape(drawing.get("credit") or "")}</text>')


def svg(board: dict, width: int = 960, height: int = 600) -> str:
    kind = (board.get("drawing") or {}).get("kind")
    if kind == "map":
        return map_svg(board, width, height)
    if kind == "calm":
        return calm_svg(board, width, height)
    pad = 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
           f'<rect width="{width}" height="{height}" fill="{BACKGROUND}"/>',
           f'<rect x="16" y="16" width="{width - 32}" height="{height - 32}" rx="28" fill="{CARD}" '
           f'stroke="{LINE}" stroke-width="3"/>']
    drawing = board.get("drawing") or {}
    right = {"moon": 300, "picture": 400}.get(drawing.get("kind"), 0)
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
    if drawing.get("kind") == "picture":
        out.append(picture(drawing, width - pad - right, y + 20, right - 10, height - y - pad - 20))
    elif right:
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
