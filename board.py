"""The teacher's own drawings: the Moon in its phase (beside an answer on
teacher-core's board), the star map (its own board, the text on its right) and
the starry sky with nothing else (the calm screen, the whole of the board).

Emkay's colours, as teacher-core's board (emkay-voice/design).
"""
import math
from html import escape
from textwrap import wrap

from ovos_teacher_core import board as core
from ovos_teacher_core.board import ACCENT, BACKGROUND, DIM, LINE, TEXT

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


def moon_svg(angle: float, south: bool = False, label: str = "") -> str:
    """The Moon in its phase with what it says under it – the drawing beside an
    answer. South of the equator it is seen the other way up: it grows from the left."""
    cx, cy, r = 150, 140, 110
    drawn = moon(cx, cy, r, float(angle))
    if south:
        drawn = f'<g transform="translate({2 * cx} 0) scale(-1 1)">{drawn}</g>'
    text = (f'<text x="{cx}" y="{cy + r + 44}" {FONT} font-size="26" fill="{DIM}" '
            f'text-anchor="middle">{escape(label)}</text>') if label else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{drawn}{text}</svg>'


def calm_svg(d: dict, width: int = 960, height: int = 600) -> str:
    """The starry sky over you and nothing else – a calm screen for the evening."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
            f'<rect width="{width}" height="{height}" fill="#000"/>'
            f'{sky_map(d, width / 2, height / 2, height / 2 - 12)}</svg>')


# ---- eclipses: drawn across the whole board, what is said under it -------------------------
#
# They move with SVG's own animation. A screen that can't play it shows the
# end of the movement, the moment the sentence is about.
def _slide(dx: float, dy: float, seconds: float) -> str:
    """From (dx, dy) away into its place, calmly."""
    return (f'<animateTransform attributeName="transform" type="translate" from="{dx} {dy}" to="0 0" '
            f'dur="{seconds}s" calcMode="spline" keyTimes="0;1" keySplines=".3 0 .4 1" fill="freeze"/>')


def _fade(attribute: str, values: str, times: str, seconds: float) -> str:
    return (f'<animate attributeName="{attribute}" values="{values}" keyTimes="{times}" dur="{seconds}s" '
            'fill="freeze"/>')


ECLIPSE_DEFS = (
    '<defs><radialGradient id="glow"><stop offset=".3" stop-color="#ffb347" stop-opacity=".75"/>'
    '<stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="sun"><stop offset="0" stop-color="#fff3c4"/><stop offset=".7" stop-color="#ffd257"/>'
    '<stop offset="1" stop-color="#ffac33"/></radialGradient>'
    '<radialGradient id="corona"><stop offset=".48" stop-color="#fff" stop-opacity=".95"/>'
    '<stop offset=".6" stop-color="#dbe8ff" stop-opacity=".45"/><stop offset="1" stop-color="#9fc4ff" stop-opacity="0"/>'
    '</radialGradient>'
    '<radialGradient id="moon" cx=".4" cy=".35"><stop offset="0" stop-color="#fbf6e6"/>'
    '<stop offset="1" stop-color="#cfc6ab"/></radialGradient>'
    '<radialGradient id="red" cx=".4" cy=".35"><stop offset="0" stop-color="#d9683c"/>'
    '<stop offset="1" stop-color="#6d2413"/></radialGradient>'
    '<radialGradient id="sea" cx=".35" cy=".35"><stop offset="0" stop-color="#5cc3ff"/>'
    '<stop offset="1" stop-color="#1464a8"/></radialGradient>'
    '<linearGradient id="shade"><stop offset="0" stop-color="#000" stop-opacity=".85"/>'
    '<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient>'
    '<clipPath id="globe"><circle r="1"/></clipPath></defs>')
_STARS = ((60, 60, 2), (150, 340, 1.6), (260, 40, 1.4), (390, 70, 2), (470, 350, 1.7), (560, 40, 1.5), (640, 330, 2),
          (720, 70, 1.7), (850, 45, 2), (910, 330, 1.6), (815, 372, 1.3), (330, 372, 1.5), (30, 230, 1.3), (930, 180, 1.5))


def _stars(extra: str = "") -> str:
    return f'<g fill="#dfe9ff">{extra}' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in _STARS) + "</g>"


def _earth(x: float, y: float, r: float) -> str:
    return (f'<g transform="translate({x} {y}) scale({r})"><circle r="1" fill="url(#sea)"/><g clip-path="url(#globe)" '
            'fill="#58b368"><path d="M-.75-.5C-.4-.95.1-.9.05-.55S-.25-.3-.3.0-.65.1-.8-.1z"/>'
            '<path d="M.2-.1C.5-.3.95-.1.85.25S.5.8.3.75.05.2.2-.1z"/><path d="M-.5.45c.2-.1.4.1.3.3s-.4.15-.45-.05z"/></g></g>')


def _line(moon_eclipse: bool) -> str:
    """The Sun, the Moon and the Earth in a line, the Moon coming into it."""
    y = 205
    out = ['<rect width="960" height="410" fill="#0e1b33"/>', _stars(), f'<circle cx="120" cy="{y}" r="190" fill="url(#glow)"/>'
                     f'<circle cx="120" cy="{y}" r="92" fill="url(#sun)"/>']
    if moon_eclipse:
        earth, mx = 560, 800
        out.append(f'<path d="M{earth} {y - 62}L930 {y - 34}V{y + 34}L{earth} {y + 62}z" fill="url(#shade)"/>')
        out.append(f'<path d="M212 {y}H{earth - 70}" stroke="#ffd257" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/>')
        out.append(_earth(earth, y, 62))
        out.append(f'<ellipse cx="{earth}" cy="{y}" rx="{mx - earth}" ry="150" fill="none" stroke="{DIM}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="3 9"/>')
        out.append(f'<g>{_slide(-70, -125, 5)}<circle cx="{mx}" cy="{y}" r="25" fill="url(#moon)"/>'
                   f'<circle cx="{mx}" cy="{y}" r="25" fill="url(#red)">{_fade("opacity", "0;0;1", "0;.75;1", 5.5)}</circle></g>')
    else:
        earth, mx = 790, 560
        out.append(f'<path d="M212 {y}H{mx - 34}" stroke="#ffd257" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/>')
        out.append(f'<ellipse cx="{earth}" cy="{y}" rx="{earth - mx}" ry="150" fill="none" stroke="{DIM}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="3 9"/>')
        out.append(_earth(earth, y, 62))
        out.append(f'<path d="M{mx} {y - 25}L{earth - 58} {y - 7}V{y + 7}L{mx} {y + 25}z" fill="url(#shade)">{_fade("opacity", "0;0;1", "0;.8;1", 5.5)}</path>'
                   f'<ellipse cx="{earth - 55}" cy="{y}" rx="6" ry="13" fill="#04101c">{_fade("opacity", "0;0;1", "0;.8;1", 5.5)}</ellipse>')
        out.append(f'<g>{_slide(70, -125, 5)}<circle cx="{mx}" cy="{y}" r="25" fill="url(#moon)"/></g>')
    return "".join(out)


def _seen_sun() -> str:
    """The Moon slides in front of the Sun, as seen from the Earth: day turns to dusk, and the corona shines."""
    x, y, r = 480, 205, 118
    return (f'<rect width="960" height="410" fill="#07101f">{_fade("fill", "#4a9fe0;#3b83bd;#07101f", "0;.6;1", 7)}</rect>'
            + _stars(_fade("opacity", "0;0;1", "0;.8;1", 7))
            + f'<circle cx="{x}" cy="{y}" r="235" fill="url(#corona)">{_fade("opacity", "0;0;1", "0;.9;1", 7.2)}</circle>'
            f'<circle cx="{x}" cy="{y}" r="200" fill="url(#glow)" opacity="0">{_fade("opacity", "1;.8;0", "0;.8;1", 7)}</circle>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#sun)"/>'
            f'<g>{_slide(-300, -60, 7)}<circle cx="{x}" cy="{y}" r="{r + 3}" fill="#0a0f18">'
            f'{_fade("fill", "#4496d6;#357aae;#0a0f18", "0;.6;1", 7)}</circle></g>')


def _seen_moon() -> str:
    """The Moon goes into the Earth's shadow, and turns red."""
    x, y, r = 480, 205, 112
    return (_stars() + f'<g>{_slide(-150, -30, 7)}<circle cx="{x}" cy="{y}" r="{r}" fill="url(#moon)"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#red)">{_fade("opacity", "0;.15;1", "0;.5;1", 7)}</circle>'
            f'<g fill="#000" fill-opacity=".13"><circle cx="{x - 38}" cy="{y - 30}" r="24"/><circle cx="{x + 30}" cy="{y + 34}" r="30"/>'
            f'<circle cx="{x + 42}" cy="{y - 48}" r="14"/><circle cx="{x - 44}" cy="{y + 46}" r="13"/></g></g>')


def _glasses() -> str:
    """Real eclipse glasses, the Sun small and safe in both."""
    lens = "".join(f'<rect x="{x}" y="140" width="190" height="120" rx="26" fill="#05070b" stroke="#2b3442" stroke-width="4"/>'
                   f'<circle cx="{x + 95}" cy="200" r="27" fill="#ff9d2e"/>' for x in (262, 508))
    return (_stars() + '<path d="M212 118q0-14 14-14h508q14 0 14 14l58 50v26l-58-14v88q0 24-24 24H560q-20 0-34-22l-22-34q-24-26-48 0l-22 '
            f'34q-14 22-34 22H236q-24 0-24-24v-88l-58 14v-26z" fill="{ACCENT}"/>' + lens)


ECLIPSES = {"line_sun": lambda: _line(False), "line_moon": lambda: _line(True), "seen_sun": _seen_sun,
            "seen_moon": _seen_moon, "glasses": _glasses}


def eclipse_svg(board: dict, width: int = 960, height: int = 600) -> str:
    """The drawing over the whole board, and the sentence being said under it."""
    text = board.get("current") or ""
    size, said = 36, wrap(text, 42)
    if len(said) > 3:
        size, said = 29, wrap(text, 52)
    y = 410 + (190 - len(said) * size * 1.25) / 2 + size * .9
    text = "".join(f'<text x="480" y="{y + i * size * 1.25:.0f}" {FONT} font-size="{size}" font-weight="bold" '
                   f'fill="{TEXT}" text-anchor="middle">{escape(row)}</text>' for i, row in enumerate(said))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">{ECLIPSE_DEFS}'
            f'<rect width="{width}" height="{height}" fill="{BACKGROUND}"/>'
            f'<svg width="960" height="410">{ECLIPSES[board["drawing"]["scene"]]()}</svg>{text}</svg>')


def svg(board: dict, width: int = 960, height: int = 600) -> str:
    """The star map and the eclipses on boards of their own; everything else on teacher-core's."""
    kind = (board.get("drawing") or {}).get("kind")
    if kind == "map":
        return map_svg(board, width, height)
    if kind == "eclipse":
        return eclipse_svg(board, width, height)
    return core.svg(board, width, height)
