"""The star map: the whole sky over the place at a time, as seen lying on your
back – the zenith in the middle, the horizon round the edge, north up and
east to the left (hold it over your head facing south and it matches the sky).

The stars are the Yale Bright Star Catalogue's (stars.json, see
tools/make_stars.py), the figures our own (constellations.py), the Sun, the
Moon and the planets Astronomy Engine's (sky.py). Everything here is numbers;
board.py draws them and the skill says them.
"""
import datetime as dt
import json
import math
from dataclasses import dataclass, field
from functools import lru_cache
from os.path import dirname, join
from typing import Dict, List, Optional, Tuple

import astronomy as ae

from . import constellations as C
from . import sky

#: the constellations to point out first – the ones that are easiest to find
EASY = ("UMa", "Ori", "Cas", "Cyg", "Leo", "Sco", "Lyr", "CMa", "Gem", "Tau", "Boo", "Peg", "Aql", "Sgr",
        "Per", "Aur", "Vir", "UMi", "Cru", "Cen")
#: the planets' colours on the map
COLOURS = {"mercury": "#c9b8a6", "venus": "#fff4c2", "mars": "#ff8a5c", "jupiter": "#ffe0a8", "saturn": "#f2d98a"}


@lru_cache(maxsize=1)
def stars() -> list:
    with open(join(dirname(__file__), "stars.json"), encoding="utf-8") as f:
        return json.load(f)["stars"]


@lru_cache(maxsize=1)
def by_bayer() -> Dict[str, list]:
    return {s[4]: s for s in stars() if s[4]}


def altaz(ra_deg: float, dec_deg: float, lst_h: float, lat: float) -> Tuple[float, float]:
    """Altitude and azimuth (degrees, azimuth from north through east)."""
    ha = math.radians((lst_h * 15 - ra_deg) % 360)
    dec, phi = math.radians(dec_deg), math.radians(lat)
    sin_alt = math.sin(dec) * math.sin(phi) + math.cos(dec) * math.cos(phi) * math.cos(ha)
    alt = math.asin(max(-1.0, min(1.0, sin_alt)))
    az = math.atan2(-math.cos(dec) * math.sin(ha),
                    math.sin(dec) * math.cos(phi) - math.cos(dec) * math.sin(phi) * math.cos(ha))
    return math.degrees(alt), math.degrees(az) % 360


def xy(alt: float, az: float) -> Tuple[float, float]:
    """A point on the map's unit disc: the zenith at (0, 0), north up, east left."""
    r = (90 - alt) / 90
    a = math.radians(az)
    return round(-r * math.sin(a), 4), round(-r * math.cos(a), 4)


@dataclass
class Map:
    when: dt.datetime
    stars: List[list] = field(default_factory=list)         # [x, y, mag]
    lines: List[list] = field(default_factory=list)         # [x1, y1, x2, y2]
    figures: Dict[str, Tuple[float, float, float]] = field(default_factory=dict)   # abbr -> (alt, az, x/y later)
    named: List[list] = field(default_factory=list)         # [x, y, star id] for the brightest named stars up
    planets: List[list] = field(default_factory=list)       # [x, y, planet, alt, az, mag]
    moon: Optional[list] = None                              # [x, y, phase angle, alt, az]


def make(place: sky.Place, when: dt.datetime, max_mag: float = 5.0) -> Map:
    t = sky.to_time(when)
    lst = (ae.SiderealTime(t) + place.lon / 15) % 24
    m = Map(when)
    pos = {}
    for s in stars():
        if s[3] > max_mag and not s[4]:
            continue
        alt, az = altaz(s[1], s[2], lst, place.lat)
        if s[4]:
            pos[s[4]] = (alt, az)
        if alt > 0 and s[3] <= max_mag:
            m.stars.append([*xy(alt, az), s[3]])
    for abbr, lines in C.LINES.items():
        used = set()
        for a, b in lines:
            A, B = C.resolve(abbr, a), C.resolve(abbr, b)
            if A in pos and B in pos and (pos[A][0] > 0 or pos[B][0] > 0):
                m.lines.append([*xy(*pos[A]), *xy(*pos[B])])
                used.update((A, B))
        up = [pos[n] for n in used if pos[n][0] > 0]
        if len(up) >= 2:
            # the middle of the figure, as a direction: the mean of unit vectors
            vx = sum(math.cos(math.radians(al)) * math.sin(math.radians(az)) for al, az in up)
            vy = sum(math.cos(math.radians(al)) * math.cos(math.radians(az)) for al, az in up)
            vz = sum(math.sin(math.radians(al)) for al, _ in up)
            alt = math.degrees(math.atan2(vz, math.hypot(vx, vy)))
            az = math.degrees(math.atan2(vx, vy)) % 360
            if alt > 5:
                m.figures[abbr] = (alt, az)
    for bayer, star_id in C.STARS.items():
        if bayer in pos and pos[bayer][0] > 8:
            m.named.append([*xy(*pos[bayer]), star_id, by_bayer()[bayer][3]])
    m.named.sort(key=lambda n: n[3])
    for p in sky.PLANETS:
        alt, az = sky.horizon(p, when, place)
        if alt > 0:
            mag = ae.Illumination(sky.BODY[p], t).mag
            m.planets.append([*xy(alt, az), p, alt, az, mag])
    alt, az = sky.horizon("moon", when, place)
    if alt > 0:
        m.moon = [*xy(alt, az), sky.moon_now(when).angle, alt, az]
    return m


def constellation_of(body: str, when: dt.datetime, place: sky.Place) -> Tuple[str, str]:
    """The IAU constellation a body stands in: ("Gem", "Gemini"), from Astronomy
    Engine's boundaries. The Latin name is for one with no name in the texts."""
    t = sky.to_time(when)
    eq = ae.Equator(sky.BODY[body], t, place.observer, False, True)
    info = ae.Constellation(eq.ra, eq.dec)
    return info.symbol, info.name
