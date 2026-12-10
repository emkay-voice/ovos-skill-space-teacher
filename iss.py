"""The International Space Station – the one part of the Space Teacher that
needs the network, so it is off until it is turned on in the control panel.

The station's orbit (a "TLE" from CelesTrak) is fetched at most once a day
and kept on the device; nothing about the device or the place is sent. The
request shows in Emkay's network log like any other. From the orbit, SGP4
(the ``sgp4`` package, MIT) works out where the station is, and this works
out when it can be seen from the place: high enough, lit by the Sun, while
the sky is dark.
"""
import datetime as dt
import math
import time
from dataclasses import dataclass
from os.path import getmtime, isfile, join
from typing import List, Optional

from . import sky

URL = "https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE"
#: fetch the orbit again after a day – it drifts, and a week-old one is minutes off
MAX_AGE = 24 * 3600
EARTH_KM = 6378.137
FLAT = 1 / 298.257223563


@dataclass
class Pass:
    start: dt.datetime
    end: dt.datetime
    start_az: float
    end_az: float
    max_alt: float


def fetch(cache_dir: str, get=None) -> Optional[List[str]]:
    """The station's two-line orbit: kept a day, fetched again after that.
    ``get(url) -> text`` is for tests. None when it can't be had."""
    path = join(cache_dir, "iss_tle.txt")
    fresh = isfile(path) and time.time() - getmtime(path) < MAX_AGE
    if not fresh:
        try:
            if get is None:
                import requests
                text = requests.get(URL, timeout=10).text
            else:
                text = get(URL)
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            if len(lines) >= 3 and lines[1].startswith("1 25544") and lines[2].startswith("2 25544"):
                with open(path, "w", encoding="ascii") as f:
                    f.write("\n".join(lines[:3]) + "\n")
        except Exception:  # noqa: BLE001 – no network: an older orbit is still better than none
            pass
    if not isfile(path):
        return None
    with open(path, encoding="ascii") as f:
        lines = [line.strip() for line in f if line.strip()]
    return lines[1:3] if len(lines) >= 3 else None


def _gmst(jd: float) -> float:
    """Greenwich mean sidereal time in radians (IAU 1982)."""
    t = (jd - 2451545.0) / 36525
    s = 67310.54841 + (876600 * 3600 + 8640184.812866) * t + 0.093104 * t * t - 6.2e-6 * t ** 3
    return math.radians((s % 86400) / 240)


def _observer(lat: float, lon: float):
    la, lo = math.radians(lat), math.radians(lon)
    e2 = FLAT * (2 - FLAT)
    n = EARTH_KM / math.sqrt(1 - e2 * math.sin(la) ** 2)
    return (n * math.cos(la) * math.cos(lo), n * math.cos(la) * math.sin(lo), n * (1 - e2) * math.sin(la))


def _look(r, jd, place):
    """(altitude, azimuth) of the station from the place."""
    g = _gmst(jd)
    x = math.cos(g) * r[0] + math.sin(g) * r[1]
    y = -math.sin(g) * r[0] + math.cos(g) * r[1]
    z = r[2]
    ox, oy, oz = _observer(place.lat, place.lon)
    dx, dy, dz = x - ox, y - oy, z - oz
    la, lo = math.radians(place.lat), math.radians(place.lon)
    east = -math.sin(lo) * dx + math.cos(lo) * dy
    north = -math.sin(la) * math.cos(lo) * dx - math.sin(la) * math.sin(lo) * dy + math.cos(la) * dz
    up = math.cos(la) * math.cos(lo) * dx + math.cos(la) * math.sin(lo) * dy + math.sin(la) * dz
    alt = math.degrees(math.atan2(up, math.hypot(east, north)))
    az = math.degrees(math.atan2(east, north)) % 360
    return alt, az


def _sunlit(r, when: dt.datetime) -> bool:
    """Is the station in sunlight, not in the Earth's shadow (a cylinder)?"""
    import astronomy as ae
    s = ae.GeoVector(ae.Body.Sun, sky.to_time(when), True)
    n = math.sqrt(s.x ** 2 + s.y ** 2 + s.z ** 2)
    sx, sy, sz = s.x / n, s.y / n, s.z / n
    along = r[0] * sx + r[1] * sy + r[2] * sz
    if along > 0:
        return True
    across = math.sqrt(max(0.0, r[0] ** 2 + r[1] ** 2 + r[2] ** 2 - along ** 2))
    return across > EARTH_KM


def passes(tle: List[str], place: sky.Place, now: dt.datetime, days: int = 3, step: int = 20,
           min_alt: float = 10) -> List[Pass]:
    """The passes in the next ``days`` that can be seen with the eye: the
    station at least ``min_alt`` up and sunlit, the Sun at least 6° down."""
    from sgp4.api import Satrec, jday
    sat = Satrec.twoline2rv(tle[0], tle[1])
    found, cur = [], None
    t = now.astimezone(dt.timezone.utc)
    stop = t + dt.timedelta(days=days)
    while t < stop:
        jd, fr = jday(t.year, t.month, t.day, t.hour, t.minute, t.second)
        err, r, _ = sat.sgp4(jd, fr)
        seen = False
        if not err:
            alt, az = _look(r, jd + fr, place)
            if alt >= min_alt and sky.altitude("sun", t, place) < -6 and _sunlit(r, t):
                seen = True
                if cur is None:
                    cur = Pass(t, t, az, az, alt)
                cur.end, cur.end_az, cur.max_alt = t, az, max(cur.max_alt, alt)
        if not seen and cur is not None:
            if (cur.end - cur.start).total_seconds() >= 60:
                found.append(cur)
            cur = None
        t += dt.timedelta(seconds=step)
    return [Pass(p.start.astimezone(place.tz), p.end.astimezone(place.tz), p.start_az, p.end_az, p.max_alt)
            for p in found]
