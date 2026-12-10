"""What's happening in the sky in the coming weeks – worked out on the
device, no network: the best time to see a planet (opposition, greatest
elongation), two planets close together, the Moon next to a bright planet,
a supermoon, the solstices and equinoxes. Eclipses and the big meteor
showers come from sky.py.
"""
import datetime as dt
import math
from dataclasses import dataclass, field
from typing import List

import astronomy as ae

from . import sky

OUTER = ("mars", "jupiter", "saturn")
BRIGHT = ("venus", "mars", "jupiter", "saturn")
#: two planets closer than this (degrees) are worth going out for
PAIR_DEG = 2.5
#: the Moon closer than this to a bright planet
MOON_DEG = 3.0
#: a full moon nearer than this (km) is a "supermoon"
SUPER_KM = 360_000


@dataclass
class Event:
    when: dt.datetime
    kind: str                    # opposition, elongation, pair, moon_near, supermoon, season, eclipse, shower
    data: dict = field(default_factory=dict)


def _local(t: ae.Time, tz) -> dt.datetime:
    return sky.local(t, tz)


def _sep(a: str, b: str, t: ae.Time) -> float:
    va = ae.GeoVector(sky.BODY[a], t, True)
    vb = ae.GeoVector(sky.BODY[b], t, True)
    return ae.AngleBetween(va, vb)


def _minima(a: str, b: str, start: ae.Time, days: int, limit: float, step: float = 0.25):
    """The times two bodies come closest, when that is under ``limit`` degrees."""
    out, t = [], start
    prev2 = prev1 = None
    for i in range(int(days / step) + 1):
        cur = start.AddDays(i * step)
        s = _sep(a, b, cur)
        if prev2 is not None and prev1[1] < prev2[1] and prev1[1] <= s and prev1[1] < limit:
            out.append(prev1)
        prev2, prev1 = prev1, (cur, s)
    return out


def coming(place: sky.Place, now: dt.datetime, days: int = 31) -> List[Event]:
    """The sky's events from now and ``days`` ahead, soonest first."""
    t0, tz = sky.to_time(now), place.tz
    stop = now + dt.timedelta(days=days)
    found: List[Event] = []

    def add(t, kind, **data):
        when = _local(t, tz) if isinstance(t, ae.Time) else t
        if now <= when <= stop:
            found.append(Event(when, kind, data))

    for p in OUTER:
        add(ae.SearchRelativeLongitude(sky.BODY[p], 0, t0), "opposition", planet=p)
    for p in ("mercury", "venus"):
        e = ae.SearchMaxElongation(sky.BODY[p], t0)
        add(e.time, "elongation", planet=p, evening=e.visibility == ae.Visibility.Evening,
            deg=round(e.elongation))
    for i, a in enumerate(BRIGHT + ("mercury",)):
        for b in (BRIGHT + ("mercury",))[i + 1:]:
            for t, s in _minima(a, b, t0, days, PAIR_DEG):
                # only worth it when the pair is far enough from the Sun to be seen
                if ae.AngleFromSun(sky.BODY[a], t) > 15:
                    add(t, "pair", planet=a, other=b, deg=max(1, round(s)))
    for p in BRIGHT:
        for t, s in _minima("moon", p, t0, days, MOON_DEG, step=0.1):
            if ae.AngleFromSun(sky.BODY[p], t) > 15:
                add(t, "moon_near", planet=p, deg=max(1, round(s)))
    t = t0
    for _ in range(2):
        full = ae.SearchMoonPhase(180, t, 40)
        if full is None:
            break
        km = ae.GeoMoon(full).Length() * ae.KM_PER_AU
        if km < SUPER_KM:
            add(full, "supermoon", km=f"{int(round(km / 1000))} 000")      # "357 000", said as thousands
        t = full.AddDays(1)
    for year in (now.year, now.year + 1):
        s = ae.Seasons(year)
        for name, tt in (("march", s.mar_equinox), ("june", s.jun_solstice), ("september", s.sep_equinox),
                         ("december", s.dec_solstice)):
            add(tt, "season", season=name)
    for e in (sky.next_lunar(place, now, years=1), sky.next_solar(place, now, years=1)):
        if e:
            add(e.peak, "eclipse", body=e.body, eclipse=e.kind)
    sh = sky.next_shower(place, now.date())
    peak = dt.datetime(sh.peak.year, sh.peak.month, sh.peak.day, 2, tzinfo=tz)
    add(peak, "shower", shower=sh.shower.id)
    found.sort(key=lambda e: e.when)
    return found
