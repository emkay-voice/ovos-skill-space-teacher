"""The sky over a place at a time, worked out on the device – no network, no words.

Everything here is numbers and ids: when the Sun rises and sets, the Moon's
phase, which planets are up while it is dark, the shooting-star showers and
the eclipses that can be seen from the place. The skill turns them into
sentences in the learner's language (``__init__.py``).

The Sun, the Moon and the planets come from Astronomy Engine by Don Cross
(MIT, https://github.com/cosinekitty/astronomy) – pure Python, so it runs in
the browser in Emkay and on small devices. It is accurate to about an
arcminute, far better than anyone sees with their eyes.

The shower dates are the International Meteor Organization's usual peaks
(SHOWERS). Peaks move by about a day from year to year, so they are said as
"about" and "the night between".
"""
import datetime as dt
from dataclasses import dataclass
from typing import List, Optional

import astronomy as ae

PLANETS = ("mercury", "venus", "mars", "jupiter", "saturn")
BODY = {"sun": ae.Body.Sun, "moon": ae.Body.Moon, "mercury": ae.Body.Mercury, "venus": ae.Body.Venus,
        "mars": ae.Body.Mars, "jupiter": ae.Body.Jupiter, "saturn": ae.Body.Saturn}
#: the eight directions, starting in the north and going round through the east
DIRS = ("n", "ne", "e", "se", "s", "sw", "w", "nw")
#: dark enough to see the planets and the brightest stars: the Sun 6° below the horizon
DUSK = -6.0
#: a planet counts as visible when it is this high (degrees) – lower, houses and trees hide it
LOW = {"mercury": 4.0, "venus": 4.0}
LOW_DEFAULT = 7.0
STEP = dt.timedelta(minutes=10)


@dataclass
class Place:
    lat: float
    lon: float
    tz: dt.tzinfo
    name: str = ""
    height: float = 0.0

    @property
    def observer(self):
        return ae.Observer(self.lat, self.lon, self.height)


# ---- time ----------------------------------------------------------------------

def to_time(when: dt.datetime) -> ae.Time:
    u = when.astimezone(dt.timezone.utc)
    return ae.Time.Make(u.year, u.month, u.day, u.hour, u.minute, u.second + u.microsecond / 1e6)


def local(t: Optional[ae.Time], tz: dt.tzinfo) -> Optional[dt.datetime]:
    if t is None:
        return None
    return t.Utc().replace(tzinfo=dt.timezone.utc).astimezone(tz)


def midnight(day: dt.date, tz: dt.tzinfo) -> dt.datetime:
    return dt.datetime(day.year, day.month, day.day, tzinfo=tz)


# ---- where something is in the sky ---------------------------------------------

def direction(azimuth: float) -> str:
    return DIRS[int(((azimuth % 360) + 22.5) // 45) % 8]


def height(altitude: float) -> str:
    """How high, in words a child can use: low, halfway up, high up."""
    return "low" if altitude < 15 else "mid" if altitude < 40 else "high"


def horizon(body: str, when: dt.datetime, place: Place):
    """(altitude, azimuth) in degrees, with the air's refraction as the eye sees it."""
    t = to_time(when)
    eq = ae.Equator(BODY[body], t, place.observer, True, True)
    hor = ae.Horizon(t, place.observer, eq.ra, eq.dec, ae.Refraction.Normal)
    return hor.altitude, hor.azimuth


def altitude(body: str, when: dt.datetime, place: Place) -> float:
    return horizon(body, when, place)[0]


# ---- the Sun ---------------------------------------------------------------------

@dataclass
class SunDay:
    day: dt.date
    rise: Optional[dt.datetime]
    set: Optional[dt.datetime]
    #: "normal", "up" (the Sun doesn't set: midnight sun) or "down" (it doesn't rise)
    kind: str = "normal"

    @property
    def length(self) -> Optional[dt.timedelta]:
        return self.set - self.rise if self.rise and self.set and self.set > self.rise else None


def sun_day(place: Place, day: dt.date) -> SunDay:
    start = to_time(midnight(day, place.tz))
    rise = local(ae.SearchRiseSet(ae.Body.Sun, place.observer, ae.Direction.Rise, start, 1.0), place.tz)
    sset = local(ae.SearchRiseSet(ae.Body.Sun, place.observer, ae.Direction.Set, start, 1.0), place.tz)
    rise = rise if rise and rise.date() == day else None
    sset = sset if sset and sset.date() == day else None
    kind = "normal"
    if rise is None and sset is None:
        kind = "up" if altitude("sun", midnight(day, place.tz) + dt.timedelta(hours=12), place) > 0 else "down"
    return SunDay(day, rise, sset, kind)


def next_sun(place: Place, now: dt.datetime, rising: bool, days: int = 2) -> Optional[dt.datetime]:
    """The next sunrise (or sunset) after ``now`` – None in a midnight sun or polar night."""
    d = ae.Direction.Rise if rising else ae.Direction.Set
    return local(ae.SearchRiseSet(ae.Body.Sun, place.observer, d, to_time(now), days), place.tz)


# ---- tonight -----------------------------------------------------------------------

@dataclass
class Night:
    start: dt.datetime            # dark enough (the Sun 6° down) – or now, if it already is
    end: dt.datetime              # morning: the Sun back up to 6° below the horizon
    sunset: Optional[dt.datetime]
    sunrise: Optional[dt.datetime]
    started: bool                 # it was already dark when asked


def night(place: Place, now: dt.datetime) -> Optional[Night]:
    """Tonight's darkness: from dusk (or now) to dawn. None when it doesn't
    get dark (a summer night far north)."""
    obs, t = place.observer, to_time(now)
    started = altitude("sun", now, place) < DUSK
    if started:
        start = now
    else:
        s = ae.SearchAltitude(ae.Body.Sun, obs, ae.Direction.Set, t, 1.2, DUSK)
        if s is None:
            return None
        start = local(s, place.tz)
    e = ae.SearchAltitude(ae.Body.Sun, obs, ae.Direction.Rise, to_time(start), 1.2, DUSK)
    if e is None:
        return None
    end = local(e, place.tz)
    sunset = local(ae.SearchRiseSet(ae.Body.Sun, obs, ae.Direction.Set,
                                    to_time(start - dt.timedelta(hours=6)), 0.5), place.tz)
    sunrise = local(ae.SearchRiseSet(ae.Body.Sun, obs, ae.Direction.Rise, to_time(start), 1.0), place.tz)
    return Night(start, end, sunset if sunset and sunset <= start else None, sunrise, started)


@dataclass
class Seen:
    """A planet while it is dark: when it is up high enough, and where."""
    planet: str
    first: dt.datetime
    last: dt.datetime
    best: dt.datetime
    best_alt: float
    best_az: float
    first_alt: float
    first_az: float
    last_alt: float
    last_az: float
    mag: float
    #: "all" night, "evening" (up at dusk, gone later), "morning" (up at dawn), "middle"
    kind: str = "all"


def planets(place: Place, n: Night) -> List[Seen]:
    """The bright planets that are up while it is dark, brightest first."""
    out = []
    for p in PLANETS:
        low = LOW.get(p, LOW_DEFAULT)
        when, hits = n.start, []
        while when <= n.end:
            alt, az = horizon(p, when, place)
            if alt >= low:
                hits.append((when, alt, az))
            when += STEP
        if not hits:
            continue
        best = max(hits, key=lambda h: h[1])
        first, last = hits[0], hits[-1]
        at_dusk = first[0] - n.start <= STEP
        at_dawn = n.end - last[0] <= STEP
        kind = "all" if at_dusk and at_dawn else "evening" if at_dusk else "morning" if at_dawn else "middle"
        mag = ae.Illumination(BODY[p], to_time(best[0])).mag
        out.append(Seen(p, first[0], last[0], best[0], best[1], best[2], first[1], first[2],
                        last[1], last[2], mag, kind))
    return sorted(out, key=lambda s: s.mag)


def why_not(planet: str, now: dt.datetime) -> str:
    """Why a planet isn't seen tonight: "sun" (too close to the Sun in the sky)
    or "day" (it is up, but only while it is light)."""
    e = ae.Elongation(BODY[planet], to_time(now))
    return "sun" if e.elongation < 18 else "day"


# ---- the Moon ------------------------------------------------------------------------

PHASES = ("new", "waxing_crescent", "first_quarter", "waxing_gibbous",
          "full", "waning_gibbous", "last_quarter", "waning_crescent")


@dataclass
class MoonNow:
    phase: str
    lit: int                    # per cent of the face that is lit
    waxing: bool
    angle: float                # 0 new, 90 first quarter, 180 full, 270 last quarter


def moon_now(when: dt.datetime) -> MoonNow:
    t = to_time(when)
    angle = ae.MoonPhase(t)
    lit = ae.Illumination(ae.Body.Moon, t).phase_fraction
    # the named phases (new, quarters, full) cover a day or so around the moment itself
    if angle < 6 or angle > 354:
        phase = "new"
    elif abs(angle - 90) < 6:
        phase = "first_quarter"
    elif abs(angle - 180) < 6:
        phase = "full"
    elif abs(angle - 270) < 6:
        phase = "last_quarter"
    else:
        phase = PHASES[1 + 2 * int(angle // 90)]
    return MoonNow(phase, int(round(lit * 100)), angle < 180, angle)


def next_phase(when: dt.datetime, angle: float, tz: dt.tzinfo) -> dt.datetime:
    """The next time the Moon has ``angle`` (0 new moon, 180 full moon)."""
    return local(ae.SearchMoonPhase(angle, to_time(when), 40), tz)


@dataclass
class MoonNight:
    up_at_dusk: bool
    rise: Optional[dt.datetime]       # rises during the night
    set: Optional[dt.datetime]        # sets during the night
    best_az: Optional[float] = None
    best_alt: Optional[float] = None


def moon_night(place: Place, n: Night) -> MoonNight:
    obs = place.observer
    up = altitude("moon", n.start, place) > 0
    days = (n.end - n.start).total_seconds() / 86400
    r = local(ae.SearchRiseSet(ae.Body.Moon, obs, ae.Direction.Rise, to_time(n.start), days), place.tz)
    s = local(ae.SearchRiseSet(ae.Body.Moon, obs, ae.Direction.Set, to_time(n.start), days), place.tz)
    best = None
    when = n.start
    while when <= n.end:
        alt, az = horizon("moon", when, place)
        if alt > 0 and (best is None or alt > best[0]):
            best = (alt, az)
        when += STEP * 3
    return MoonNight(up, r, s, best[1] if best else None, best[0] if best else None)


# ---- shooting stars --------------------------------------------------------------------

@dataclass
class Shower:
    id: str
    peak: tuple            # (month, day) of the usual peak night's *second* date: 14 Dec = night 13–14
    active: tuple          # ((month, day), (month, day))
    zhr: int               # under a perfectly dark sky with the radiant overhead
    evening: bool = False  # worth watching from the evening (else: after midnight)
    south: bool = False    # the radiant is low from the north – fewer here


#: International Meteor Organization, Meteor Shower Calendar (the usual dates)
SHOWERS = (
    Shower("quadrantids", (1, 4), ((12, 28), (1, 12)), 80),
    Shower("lyrids", (4, 23), ((4, 14), (4, 30)), 18),
    Shower("eta_aquariids", (5, 6), ((4, 19), (5, 28)), 50, south=True),
    Shower("perseids", (8, 13), ((7, 17), (8, 24)), 100, evening=True),
    Shower("orionids", (10, 22), ((10, 2), (11, 7)), 20),
    Shower("leonids", (11, 18), ((11, 6), (11, 30)), 15),
    Shower("geminids", (12, 14), ((12, 4), (12, 20)), 150, evening=True),
    Shower("ursids", (12, 22), ((12, 17), (12, 26)), 10),
)


def _in(day: dt.date, md: tuple) -> dt.date:
    return dt.date(day.year, md[0], md[1])


def _active(s: Shower, day: dt.date) -> bool:
    a, b = s.active
    lo, hi = _in(day, a), _in(day, b)
    if lo <= hi:
        return lo <= day <= hi
    return day >= lo or day <= hi          # over New Year


@dataclass
class ShowerNight:
    shower: Shower
    peak: dt.date          # the morning after the best night
    active_now: bool
    moon_lit: int          # per cent of the Moon lit on the peak night


def next_shower(place: Place, today: dt.date, big_only: bool = True) -> ShowerNight:
    """The shower going on now, or the next one to peak. With ``big_only`` the
    small showers (fewer than 20 an hour at best) are passed over unless active now."""
    best = None
    for s in SHOWERS:
        peak = _in(today, s.peak)
        if peak < today - dt.timedelta(days=1):
            peak = dt.date(today.year + 1, *s.peak)
        active = _active(s, today) and peak - today <= dt.timedelta(days=12)
        if big_only and s.zhr < 20 and not active:
            continue
        key = (not active, peak)
        if best is None or key < best[0]:
            best = (key, s, peak, active)
    _, s, peak, active = best
    when = dt.datetime(peak.year, peak.month, peak.day, 1, tzinfo=place.tz)
    return ShowerNight(s, peak, active, moon_now(when).lit)


# ---- eclipses ----------------------------------------------------------------------------

@dataclass
class Eclipse:
    body: str                 # "moon" or "sun"
    kind: str                 # "partial", "total" or "annular"
    peak: dt.datetime
    altitude: float           # how high the Moon or Sun is at the peak
    obscuration: Optional[float] = None    # how much of the Sun is covered (0–1)
    start: Optional[dt.datetime] = None
    end: Optional[dt.datetime] = None


KINDS = {ae.EclipseKind.Partial: "partial", ae.EclipseKind.Total: "total", ae.EclipseKind.Annular: "annular",
         ae.EclipseKind.Penumbral: "penumbral"}


def next_lunar(place: Place, now: dt.datetime, years: int = 6) -> Optional[Eclipse]:
    """The next eclipse of the Moon that can be seen from the place: partial or
    total (the faint penumbral ones are passed over), with the Moon up at its peak."""
    info = ae.SearchLunarEclipse(to_time(now))
    stop = now + dt.timedelta(days=365 * years)
    while True:
        peak = local(info.peak, place.tz)
        if peak > stop:
            return None
        kind = KINDS.get(info.kind)
        if kind in ("partial", "total"):
            alt = altitude("moon", peak, place)
            if alt > 2:
                half = dt.timedelta(minutes=info.sd_partial)
                return Eclipse("moon", kind, peak, alt, start=peak - half, end=peak + half)
        info = ae.NextLunarEclipse(info.peak)


def next_solar(place: Place, now: dt.datetime, years: int = 12) -> Optional[Eclipse]:
    """The next eclipse of the Sun that can be seen from the place, with the Sun up."""
    info = ae.SearchLocalSolarEclipse(to_time(now), place.observer)
    stop = now + dt.timedelta(days=365 * years)
    while True:
        peak = local(info.peak.time, place.tz)
        if peak > stop:
            return None
        if info.peak.altitude > 2 and info.obscuration and info.obscuration > 0.05:
            return Eclipse("sun", KINDS.get(info.kind, "partial"), peak, info.peak.altitude,
                           obscuration=info.obscuration,
                           start=local(info.partial_begin.time, place.tz),
                           end=local(info.partial_end.time, place.tz))
        info = ae.NextLocalSolarEclipse(info.peak.time, place.observer)


# ---- star signs ---------------------------------------------------------------------------
#: the twelve signs of the calendar, from 0° of the Sun's ecliptic longitude (the March equinox)
SIGNS = ("Ari", "Tau", "Gem", "Cnc", "Leo", "Vir", "Lib", "Sco", "Sgr", "Cap", "Aqr", "Psc")


@dataclass
class SunSign:
    constellation: str      # where the Sun really is, by the IAU's boundaries (e.g. "Oph")
    sign: str               # the calendar's sign, by the Sun's longitude (e.g. "Sgr")

    @property
    def same(self) -> bool:
        return self.constellation == self.sign


def sun_sign(when: dt.datetime) -> SunSign:
    """Which constellation the Sun stands in, and which star sign the calendar
    says – they have drifted apart by almost a whole sign since the signs were
    named, because the Earth's axis slowly wobbles (precession)."""
    t = to_time(when)
    eq = ae.EquatorFromVector(ae.GeoVector(ae.Body.Sun, t, True))     # J2000, as the boundaries are
    con = ae.Constellation(eq.ra, eq.dec).symbol
    lon = ae.SunPosition(t).elon                                       # the true ecliptic of the date
    return SunSign(con, SIGNS[int(lon // 30) % 12])


def distance_km(body: str, when: dt.datetime) -> float:
    """How far a body is from the Earth right now, in km."""
    return ae.GeoVector(BODY[body], to_time(when), True).Length() * ae.KM_PER_AU
