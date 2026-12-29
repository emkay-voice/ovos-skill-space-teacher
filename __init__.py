"""Space Teacher: the sky where you are – the Sun, the Moon, the planets,
shooting stars and eclipses – the star map, and lessons about space.

The everyday part: "what can I see in the sky tonight?", "when does the sun
set?", "when is it full moon?", "can I see Jupiter tonight?", "when are there
shooting stars?", "when is the next eclipse?". Everything is worked out on the
device for the place and the time (sky.py, with Astronomy Engine) – no
network, so it works in Emkay Light and offline. "Show me the star map" draws
the sky over you (starmap.py, board.py).

The lessons are talks with small questions, by level (engines/): level 1 for
the youngest, level 2 for the older children, plus the games "How big? How
far?" and "Which planet?".

The place is ``location`` in mycroft.conf. When there is none, or it is
OpenVoiceOS' default (Lawrence, Kansas – nobody chose it), the teacher says
so and how to set it, instead of answering for the wrong sky.

Built on ovos-teacher-core: the learners, the listening, the screen, the
safety layer, answering in OVOS' common query, and what a teacher that mostly
answers needs – an Answer said line by line with its board and its offer, the
device's place, clock times, dates and durations in every language, a picture
before a talk and a screen that repeats until "stop".
"""
import datetime as dt
import random
import re
import time
from os.path import dirname, join
from typing import Optional

from ovos_teacher_core import report
from ovos_teacher_core.answer import Answer
from ovos_teacher_core.engine import CHOICE
from ovos_teacher_core.progress import TopicsProgress
from ovos_teacher_core.skill import TeacherSkill, default_parse
from ovos_teacher_core.speech import FullDate, Renderer, Said
from ovos_utils import classproperty
from ovos_utils.process_utils import RuntimeRequirements

from . import board, events, iss, sky, spacenews, starmap
from .engines import ASK, ORDER, TOPICS, all_engines, level_for, level_of

#: the questions, most particular first: the first whose phrases are in the
#: sentence answers it ("when is the next full moon" is about the full moon,
#: not the Moon in general)
ASKS = ("q_sun_sign", "q_people", "q_iss", "q_live", "q_launches", "q_probes", "q_events", "q_eclipse_sun",
        "q_eclipse_moon", "q_eclipse", "q_meteors", "q_full_moon", "q_new_moon", "q_moon_phase", "q_moon",
        "q_sunrise", "q_sunset", "q_daylength", "q_map", "q_planets", "q_tonight")
FAINT = ("uranus", "neptune")
#: how sure the teacher is that a question is its own – high: the sky here is
#: worked out, Wikipedia can't know it
CONF = 0.92
#: after these answers: "shall I show it on the star map?"
MAP_AFTER = ("q_tonight", "q_planets", "planet")
#: a NASA picture shown before these talks (pictures/, tools/get_pictures.py)
PICTURES = {"day_night": "blue_marble", "solar_system": "earth_mars", "spaceflight": "earthrise",
            "how_big": "pale_blue_dot"}
PICTURE_CREDITS = {"blue_marble": "NASA", "earthrise": "NASA", "pale_blue_dot": "NASA/JPL-Caltech",
                   "earth_mars": "NASA/JPL"}
#: the calm starry screen: a new picture every 5 minutes, for 3 hours at most
CALM_EVERY, CALM_FOR = 300, 3 * 3600
#: how many days ahead the space station's passes are looked for
ISS_DAYS = 3
#: the probes, farthest first, and the Mars rovers (worked out offline)
PROBE_ORDER = tuple(spacenews.PROBES) + ("mars",)
#: "what's happening in the sky": how far ahead, and how many events at most
EVENT_DAYS, EVENT_MAX = 31, 6


def _norm(text: str) -> str:
    text = re.sub(r"[^\w\s]", " ", (text or "").lower().replace("-", " "))
    return f" {' '.join(text.split())} "


class SpaceTeacherSkill(TeacherSkill):
    teacher_id = "space"

    @classproperty
    def runtime_requirements(self):
        # everything is worked out on the device; only the space station, when it is
        # turned on, fetches its orbit once a day – without it, it says so
        return RuntimeRequirements(
            internet_before_load=False, network_before_load=False,
            requires_internet=False, requires_network=False,
            no_internet_fallback=True, no_network_fallback=True)

    @property
    def curriculum_dir(self):
        return join(dirname(__file__), "curriculum")

    @property
    def locale_root(self):
        return join(dirname(__file__), "locale")

    def make_engines(self):
        return all_engines()

    def make_progress(self, path, owner):
        # only "topic gone through" – nothing about where the learner lives or looks
        return TopicsProgress(path, owner=owner)

    def initialize(self):
        super().initialize()
        self.clock = None           # a fixed "now" for tests, the guide and demos
        for name in ("tonight", "sun", "moon", "planets", "meteors", "eclipse", "map", "sign", "iss", "events", "launches", "people", "live", "probes"):
            self.register_intent_file(f"{name}.intent", self.handle_sky)
        self.register_intent_file("find.intent", self.handle_find)
        self.register_intent_file("calm.intent", self.handle_calm)

    # ---- where and when ---------------------------------------------------------
    def sky_place(self) -> Optional[sky.Place]:
        """The device's place (teacher-core's place.py) – None when it has none,
        or OpenVoiceOS' default that nobody chose."""
        p = self.place(need_coordinates=True)
        return sky.Place(p.lat, p.lon, p.tz, p.town) if p else None

    def now(self, place: sky.Place) -> dt.datetime:
        if self.clock:
            return self.clock.astimezone(place.tz)
        return dt.datetime.now(place.tz)

    # ---- how values are said and written ------------------------------------------
    def _words(self, lang=None) -> Renderer:
        lang = lang or self.lang
        if not hasattr(self, "_renderers"):
            self._renderers = {}
        if lang not in self._renderers:
            self._renderers[lang] = Renderer(lang, [self.locale_root], self.say_value)
        return self._renderers[lang]

    #: fields whose value is an id said with a word from the texts
    FIELD_WORDS = {"planet": "name_", "dir": "dir_", "best_dir": "dir_", "from_dir": "dir_", "to_dir": "dir_", "other": "name_",
                   "height": "height_",
                   "shower": "shower_", "at_start": "", "con": "con_"}

    def _sky_value(self, value, field, lang):
        if isinstance(value, str):
            prefix = self.FIELD_WORDS.get(field.lower())
            if prefix is not None and self._words(lang).has(prefix + value):
                return self._words(lang).line(prefix + value)
        return None

    def about(self, when: dt.datetime, step: int = 5) -> dt.datetime:
        """A time rounded to ``step`` minutes – "about 16.10", not "16.07"."""
        minutes = round((when.hour * 60 + when.minute + when.second / 60) / step) * step
        return when.replace(hour=0, minute=0, second=0, microsecond=0) + dt.timedelta(minutes=minutes)

    def line(self, r: Renderer, key: str, data: Optional[dict] = None):
        """A text said and written, times, dates and lengths in teacher-core's
        words: "today" and "tomorrow" only where a day is asked about (``day``)
        – a night of shooting stars is always said with its date – and a length
        under a minute in seconds (the light from the James Webb telescope)."""
        out = {}
        for k, v in (data or {}).items():
            if isinstance(v, dt.date) and not isinstance(v, dt.datetime) and k != "day":
                v = FullDate(v)
            elif isinstance(v, dt.timedelta) and v.total_seconds() < 59.5:
                v = Said(r.line("dur_seconds", {"n": max(1, int(round(v.total_seconds())))}))
            out[k] = v
        return r.pair(key, out)

    # ---- the answers ---------------------------------------------------------------------
    def _found(self, said: str, name: str, lang) -> int:
        """How long the longest phrase of ``name``.voc in ``said`` is (0: none)."""
        best = 0
        for phrase in self.voc_list(name, lang) or []:
            p = _norm(phrase)
            if p.strip() and p in said:
                best = max(best, len(p))
        return best

    def what(self, utterance: str, lang=None) -> Optional[str]:
        """Which sky question ``utterance`` is – a q_ name, "planet:<id>", or None."""
        lang = lang or self.lang
        said = _norm(utterance)
        named = [p for p in sky.PLANETS + FAINT + ("earth",) if self._found(said, "name_" + p, lang)]
        for q in ASKS:
            if not self._found(said, q, lang):
                continue
            if q in ("q_planets", "q_tonight") and len(named) == 1:
                return "planet:" + named[0]
            return q
        if len(named) == 1 and self._found(said, "q_see", lang):
            return "planet:" + named[0]
        return None

    def wants_tomorrow(self, utterance: str, lang=None) -> Optional[bool]:
        said = _norm(utterance)
        if self._found(said, "day_tomorrow", lang or self.lang):
            return True
        if self._found(said, "day_today", lang or self.lang):
            return False
        return None

    def sky_answer(self, utterance: str, kind: Optional[str] = None) -> Optional[Answer]:
        """The answer to a question about the sky here, or None if it isn't one."""
        kind = kind or self.what(utterance)
        if not kind:
            return None
        r = self._teacher().renderer
        if kind.startswith("q_eclipse") and self._found(_norm(utterance), "q_explain", self.lang):
            return self.eclipse_explained(kind, r)         # the same from everywhere: no place, no date
        place = self.sky_place()
        if place is None and kind == "q_sun_sign":
            # where the Sun stands among the stars is the same from everywhere on Earth
            place = sky.Place(0.0, 0.0, dt.timezone.utc, "")
        if place is None:
            return self.no_place(r)
        now = self.now(place)
        r.clock = lambda: self.now(place).date()
        a = self._sky_answer(kind, utterance, place, now, r)
        a.kind, a.conf = kind.split(":")[0], CONF
        if a.kind in MAP_AFTER and self.has_screen():
            a.offer, a.then = "qa_offer_map", "map"        # "shall I show it on the star map?"
        return a

    def no_place(self, r) -> Answer:
        return Answer(r.pair("title_no_place")[1]).add(r.pair("no_place"))

    def _sky_answer(self, kind, utterance, place, now, r) -> Answer:
        if kind.startswith("planet:"):
            return self.planet_answer(kind.split(":", 1)[1], place, now, r)
        if kind == "q_map":
            return self.map_answer(place, now, r)
        if kind == "q_sun_sign":
            return self.sign_answer(place, now, r)
        if kind == "q_iss":
            return self.iss_answer(place, now, r)
        if kind == "q_events":
            return self.events_answer(place, now, r)
        if kind == "q_launches":
            return self.launches_answer(place, now, r)
        if kind == "q_people":
            return self.people_answer(place, now, r)
        if kind == "q_live":
            return self.live_answer(place, now, r)
        if kind == "q_probes":
            return self.probes_answer(utterance, place, now, r)
        if kind == "q_tonight":
            return self.tonight(place, now, r)
        if kind == "q_planets":
            return self.planets_answer(place, now, r)
        if kind in ("q_sunrise", "q_sunset", "q_daylength"):
            return self.sun_answer(kind, place, now, r, self.wants_tomorrow(utterance))
        if kind in ("q_moon_phase", "q_moon", "q_full_moon", "q_new_moon"):
            return self.moon_answer(kind, place, now, r)
        if kind == "q_meteors":
            named = [s.id for s in sky.SHOWERS if self._found(_norm(utterance), "shower_" + s.id, self.lang)]
            return self.meteors_answer(place, now, r, named[0] if len(named) == 1 else None)
        return self.eclipse_answer(kind, place, now, r)

    # the Sun
    def sun_answer(self, kind, place, now, r, tomorrow) -> Answer:
        a = Answer(r.pair("title_sun")[1], place.name)
        today = now.date()
        day = today + dt.timedelta(days=1) if tomorrow else today
        sd = sky.sun_day(place, day)
        if sd.kind != "normal":
            return a.add(self.line(r, f"sun_{sd.kind}_all", {"day": day}))
        if kind == "q_daylength":
            a.add(self.line(r, "sun_length", {"day": day, "length": sd.length}))
            return a.add(self.line(r, "sun_times", {"rise": sd.rise, "set": sd.set}))
        rising = kind == "q_sunrise"
        when = sd.rise if rising else sd.set
        if tomorrow is None and when < now:
            # asked after today's: tomorrow's – and what today's was
            nxt = sky.sun_day(place, today + dt.timedelta(days=1))
            if not rising:
                a.add(self.line(r, "sun_set_past", {"time": sd.set}))
            if (nxt.rise if rising else nxt.set):
                a.add(self.line(r, "sun_rise" if rising else "sun_set_next",
                                {"time": nxt.rise if rising else nxt.set, "day": nxt.day}))
            sd = nxt
        else:
            a.add(self.line(r, "sun_rise" if rising else "sun_set", {"time": when, "day": day}))
        if sd.length:
            a.add(self.line(r, "sun_length_short", {"length": sd.length}))
        solstice = self.solstice_near(now)
        if solstice:
            a.add(self.line(r, solstice[0], {"date": solstice[1]}))
        return a

    def solstice_near(self, now: dt.datetime):
        """("solstice_winter", date) within a week of the shortest or longest day."""
        import astronomy as ae
        s = ae.Seasons(now.year)
        for key, t in (("solstice_winter", s.dec_solstice), ("solstice_summer", s.jun_solstice)):
            day = sky.local(t, now.tzinfo).date()
            if 0 <= (day - now.date()).days <= 7:
                return key, day
        return None

    # the Moon
    def moon_line(self, now, r):
        m = sky.moon_now(now)
        return self.line(r, f"moon_is_{m.phase}", {"lit": m.lit}), m

    def moon_drawing(self, m, place, r) -> dict:
        return {"kind": "svg", "svg": board.moon_svg(m.angle, place.lat < 0, r.pair("moon_label", {"lit": m.lit})[1])}

    def moon_answer(self, kind, place, now, r) -> Answer:
        m = sky.moon_now(now)
        a = Answer(r.pair("title_moon")[1], place.name, self.moon_drawing(m, place, r))
        if kind == "q_full_moon":
            if m.phase == "full":
                was = sky.next_phase(now - dt.timedelta(days=2), 180, place.tz)
                if was <= now:
                    a.add(self.line(r, "full_was", {"day": was.date(), "time": was}))
                    nxt = sky.next_phase(now + dt.timedelta(days=2), 180, place.tz)
                    return a.add(self.full_line(r, "full_after", nxt))
            return a.add(self.full_line(r, "full_next", sky.next_phase(now, 180, place.tz)))
        if kind == "q_new_moon":
            return a.add(self.full_line(r, "new_next", sky.next_phase(now, 0, place.tz)))
        a.add(self.moon_line(now, r)[0])
        if kind == "q_moon":
            n = sky.night(place, now)
            if n:
                a.add(self.moon_tonight(place, n, r))
        if m.phase != "full":
            a.add(self.full_line(r, "full_next", sky.next_phase(now, 180, place.tz)))
        return a

    def full_line(self, r, key, when: dt.datetime):
        """Full (or new) moon: "natten til torsdag den 24. december, klokken 2.28"
        when it is in the small hours."""
        if when.hour < 6 and r.has(key + "_night"):
            return self.line(r, key + "_night", {"day": when.date(), "time": when})
        return self.line(r, key, {"day": when.date(), "time": when})

    def moon_tonight(self, place, n: sky.Night, r):
        mn = sky.moon_night(place, n)
        at_start = "at_now" if n.started else "at_dusk"
        if mn.up_at_dusk:
            _, az = sky.horizon("moon", n.start, place)
            if mn.set:
                return self.line(r, "moon_up_until", {"dir": sky.direction(az), "set": mn.set,
                                                      "at_start": at_start})
            return self.line(r, "moon_up_all", {"dir": sky.direction(az), "at_start": at_start})
        if mn.rise:
            _, az = sky.horizon("moon", mn.rise + dt.timedelta(minutes=30), place)
            return self.line(r, "moon_rises", {"rise": mn.rise, "dir": sky.direction(az)})
        return self.line(r, "moon_not_up", {})

    # the planets
    def planet_line(self, s: sky.Seen, n: sky.Night, r):
        midnight = sky.midnight(n.start.date() + dt.timedelta(days=1), n.start.tzinfo)
        kind = s.kind
        if kind == "morning" and s.first < midnight + dt.timedelta(minutes=30):
            kind = "rises"              # up in the evening and the rest of the night
        data = {"planet": s.planet, "dir": sky.direction(s.first_az), "best_dir": sky.direction(s.best_az),
                "height": sky.height(s.first_alt), "first": self.about(s.first), "last": self.about(s.last),
                "best": self.about(s.best, 30), "at_start": "at_now" if n.started else "at_dusk"}
        if kind == "all" and abs(s.best_az - s.first_az) < 20:
            kind = "evening_all"         # high and still all night: no "highest at"
        return self.line(r, f"planet_{kind}", data)

    def planets_lines(self, place, n, r, a: Answer):
        seen = sky.planets(place, n)
        if not seen:
            a.add(self.line(r, "planets_none", {}))
            return seen
        a.add(self.line(r, "planets_intro" if len(seen) > 1 else "planets_intro_one", {}))
        for s in sorted(seen, key=lambda s: s.first):          # in the order they show up

            a.add(self.planet_line(s, n, r))
            if r.has("note_" + s.planet):
                a.add(self.line(r, "note_" + s.planet, {}))
        return seen

    def planets_answer(self, place, now, r) -> Answer:
        a = Answer(r.pair("title_planets")[1], place.name)
        n = sky.night(place, now)
        if n is None:
            return a.add(self.line(r, "tonight_not_dark", {"place": place.name}))
        self.planets_lines(place, n, r, a)
        return a.add(self.line(r, "clouds", {}))

    def planet_answer(self, planet, place, now, r) -> Answer:
        a = Answer(r.pair("title_planets")[1], place.name)
        if planet == "earth":
            return a.add(self.line(r, "planet_earth", {}))
        if planet in FAINT:
            return a.add(self.line(r, "planet_faint", {"planet": planet}))
        n = sky.night(place, now)
        seen = [s for s in sky.planets(place, n) if s.planet == planet] if n else []
        if not seen:
            return a.add(self.line(r, "planet_not_" + sky.why_not(planet, now), {"planet": planet}))
        a.add(self.planet_line(seen[0], n, r))
        if r.has("note_" + planet):
            a.add(self.line(r, "note_" + planet, {}))
        a.add(self.line(r, "planet_in", {"planet": planet, "con": self.con(r, *starmap.constellation_of(
            planet, seen[0].best, place))}))
        return a.add(self.line(r, "clouds", {}))

    # tonight
    def tonight(self, place, now, r) -> Answer:
        m = sky.moon_now(now)
        a = Answer(r.pair("title_tonight")[1], place.name, self.moon_drawing(m, place, r))
        n = sky.night(place, now)
        if n is None:
            return a.add(self.line(r, "tonight_not_dark", {"place": place.name}))
        if n.started:
            a.add(self.line(r, "tonight_dark_now", {"end": self.about(n.end)}))
        else:
            key = "tonight_sun_was" if n.sunset and n.sunset <= now else "tonight_sun_sets"
            a.add(self.line(r, key, {"set": n.sunset or n.start, "dark": self.about(n.start)}))
        a.add(self.moon_line(now, r)[0])
        a.add(self.moon_tonight(place, n, r))
        self.planets_lines(place, n, r, a)
        sh = sky.next_shower(place, now.date())
        eve = sh.peak - dt.timedelta(days=1)
        night_of = n.start.date() if n.start.hour >= 12 else n.start.date() - dt.timedelta(days=1)
        if eve == night_of:
            a.add(self.line(r, "tonight_meteors_peak", {"shower": sh.shower.id}))
        elif sh.active_now and 0 < (eve - night_of).days <= 4:
            a.add(self.line(r, "tonight_meteors_soon", {"shower": sh.shower.id,
                                                        "night": self.night_of(r, sh.peak)}))
        return a.add(self.line(r, "clouds", {}))

    # the star map
    def con(self, r, abbr: str, latin: str = ""):
        """A constellation as said: its name in the texts, else its Latin name."""
        return abbr if r.has("con_" + abbr) else Said(latin or abbr)

    def star_name(self, star_id: str, r) -> str:
        return r.line("name_star_" + star_id) if r.has("name_star_" + star_id) else star_id

    def map_drawing(self, m: starmap.Map, place, r) -> dict:
        labels = [[*starmap.xy(alt, az), r.pair("con_" + abbr)[1]]
                  for abbr, (alt, az) in m.figures.items() if r.has("con_" + abbr)]
        return {"kind": "map", "stars": m.stars, "lines": m.lines, "labels": labels,
                "named": [[x, y, self.star_name(sid, r)] for x, y, sid, _ in m.named[:8]],
                "planets": [[x, y, r.pair("name_" + p)[1], starmap.COLOURS[p]] for x, y, p, *_ in m.planets],
                "moon": m.moon[:3] if m.moon else None, "south": place.lat < 0,
                "dirs": {k: r.pair("map_" + k)[1] for k in "nesw"}}

    def map_answer(self, place, now, r) -> Answer:
        """The sky right now – or tonight, when it is dark – on the star map, and
        the easiest things on it to find."""
        n = sky.night(place, now)
        when = now if (n is None or n.started) else self.about(n.start)
        m = starmap.make(place, when)
        a = Answer(r.pair("title_map")[1], place.name, self.map_drawing(m, place, r))
        a.add(self.line(r, "map_intro_now" if when == now else "map_intro_later", {"place": place.name, "time": when}))
        a.add(self.line(r, "map_hold", {}))
        if m.planets:
            x, y, p, alt, az, mag = min(m.planets, key=lambda q: q[5])
            a.add(self.line(r, "map_planet", {"planet": p, "height": sky.height(alt), "dir": sky.direction(az)}))
        shown = 0
        for abbr in starmap.EASY:
            if abbr in m.figures and m.figures[abbr][0] > 20 and shown < 2:
                alt, az = m.figures[abbr]
                a.add(self.line(r, "map_figure", {"con": abbr, "height": sky.height(alt),
                                                  "dir": sky.direction(az)}))
                shown += 1
        return a

    # star signs: where the Sun really is, and the calendar's sign
    def sign_answer(self, place, now, r) -> Answer:
        s = sky.sun_sign(now)
        a = Answer(r.pair("title_sign")[1], place.name)
        a.add(self.line(r, "sign_sun_in", {"con": s.constellation}))
        if s.same:
            a.add(self.line(r, "sign_same", {"con": s.sign}))
        else:
            a.add(self.line(r, "sign_calendar", {"con": s.sign}))
            a.add(self.line(r, "sign_why", {}))
        if s.constellation == "Oph":
            a.add(self.line(r, "sign_oph", {}))
        return a.add(self.line(r, "sign_astrology", {}))

    # "what will you see tonight?": go out and find it
    def find_targets(self, place, now):
        """Up to three things to go out and find tonight, easiest first: the
        Moon, the brightest planet, an easy constellation – with where to look."""
        n = sky.night(place, now)
        when = now if (n is None or n.started) else self.about(n.start + dt.timedelta(minutes=30))
        m = starmap.make(place, when)
        found = []
        if m.moon and m.moon[3] > 8:
            found.append(("moon", None, m.moon[3], m.moon[4]))
        planets = [p for p in m.planets if p[3] > 8 and p[2] not in FAINT]
        if planets:
            x, y, p, alt, az, mag = min(planets, key=lambda q: q[5])
            found.append(("planet", p, alt, az))
        for abbr in starmap.EASY:
            if abbr in m.figures and m.figures[abbr][0] > 20:
                found.append(("figure", abbr, *m.figures[abbr][:2]))
                break
        return when, found

    def handle_find(self, message):
        r = self._teacher().renderer
        place = self.sky_place()
        if place is None:
            self.say_answer(self.no_place(r))
            return
        now = self.now(place)
        r.clock = lambda: now.date()
        when, found = self.find_targets(place, now)
        a = Answer(r.pair("title_find")[1], place.name)
        a.add(self.line(r, "find_intro_now" if when == now else "find_intro_later", {"time": when}))
        if not found:
            self.say_answer(a.add(self.line(r, "find_nothing", {})))
            return
        a.add(self.line(r, "find_eyes", {}))
        self.say_answer(a)
        for kind, what, alt, az in found:
            data = {"planet": what, "con": what, "dir": sky.direction(az), "height": sky.height(alt)}
            b = Answer(r.pair("title_find")[1], place.name).add(self.line(r, f"find_{kind}", data))
            self.say_answer(b)
            got = self.ask_yesno(r.line("find_found_q"))
            if got == "yes":
                self._say("find_yes")
            elif got == "no":
                self._say(f"find_hint_{kind}", data)
            else:
                break
        self._say("find_done")

    # shooting stars
    def meteors_answer(self, place, now, r, shower_id=None) -> Answer:
        today = now.date()
        a = Answer(r.pair("title_meteors")[1], place.name)
        if shower_id:
            sh = self.shower_named(place, today, shower_id)
        else:
            sh = sky.next_shower(place, today)
        s, eve = sh.shower, sh.peak - dt.timedelta(days=1)
        night_of = today if now.hour >= 12 else today - dt.timedelta(days=1)
        data = {"shower": s.id, "night": self.night_of(r, sh.peak), "n": s.zhr}
        if eve == night_of:
            a.add(self.line(r, "meteors_tonight", data))
        elif sh.active_now:
            a.add(self.line(r, "meteors_active", data))
        else:
            a.add(self.line(r, "meteors_next" if not shower_id else "meteors_named", data))
        a.add(self.line(r, "meteors_rate", data))
        a.add(self.line(r, "meteors_evening" if s.evening else "meteors_late", data))
        if s.south:
            a.add(self.line(r, "meteors_south", data))
        a.add(self.line(r, "meteors_moon_bright" if sh.moon_lit >= 50 else "meteors_moon_dark", data))
        return a.add(self.line(r, "meteors_what", data))

    @staticmethod
    def night_of(r, morning: dt.date) -> dt.date:
        """The date a night is called by: the evening's in English ("the night
        of Sunday, December 13"), the morning's in Danish ("natten til mandag
        den 14. december") – ``night_date`` in the texts."""
        if r.has("night_date") and r.line("night_date").strip() == "eve":
            return morning - dt.timedelta(days=1)
        return morning

    def shower_named(self, place, today, shower_id) -> sky.ShowerNight:
        s = next(x for x in sky.SHOWERS if x.id == shower_id)
        peak = dt.date(today.year, *s.peak)
        if peak < today - dt.timedelta(days=1):
            peak = dt.date(today.year + 1, *s.peak)
        active = sky._active(s, today) and (peak - today).days <= 12
        when = dt.datetime(peak.year, peak.month, peak.day, 1, tzinfo=place.tz)
        return sky.ShowerNight(s, peak, active, sky.moon_now(when).lit)

    # what's happening in the sky in the coming weeks – offline
    def events_answer(self, place, now, r) -> Answer:
        a = Answer(r.pair("title_events")[1], place.name)
        found = events.coming(place, now, EVENT_DAYS)[:EVENT_MAX]
        if not found:
            return a.add(self.line(r, "events_none", {"days": EVENT_DAYS}))
        a.add(self.line(r, "events_intro", {"days": EVENT_DAYS}))
        for e in found:
            d = {"day": e.when.date(), **e.data}
            if e.kind == "elongation":
                key = "ev_elong_evening" if e.data["evening"] else "ev_elong_morning"
            elif e.kind == "season":
                north = place.lat >= 0
                if e.data["season"] in ("march", "september"):
                    key = "ev_equinox"
                else:
                    longest = (e.data["season"] == "june") == north
                    key = "ev_solstice_long" if longest else "ev_solstice_short"
            elif e.kind == "eclipse":
                key = f"ev_eclipse_{e.data['body']}"
            else:
                key = f"ev_{e.kind}"
            a.add(self.line(r, key, {k: v for k, v in d.items() if k not in ("evening", "season", "body", "eclipse")}))
        return a

    # news from space: launches, landings, who's up there, the probes, live – each off until turned on
    def news_dir(self) -> str:
        return self.iss_dir()

    def km_words(self, km: float, r: Renderer) -> str:
        """ "25,9 milliarder kilometer", "740 millioner kilometer", "1,5 millioner kilometer"."""
        sep = r.line("decimal_sep") if r.has("decimal_sep") else "."
        if km >= 1e9:
            n, key = km / 1e9, "dist_billion"
        else:
            n, key = km / 1e6, "dist_million"
        text = f"{n:.0f}" if n >= 10 else f"{n:.1f}".replace(".", sep)
        return r.line(key, {"n": text})

    def launches_answer(self, place, now, r) -> Answer:
        a = Answer(r.pair("title_launches")[1], place.name)
        if not self.settings.get("space_news", False):
            return a.add(self.line(r, "news_off", {}))
        get = getattr(self, "news_get", None)
        found = spacenews.launches(self.news_dir(), now, get)
        if found is None:
            return a.add(self.line(r, "news_no_net", {}))
        for x in found:
            d = {"day": x.when.astimezone(place.tz).date(), "time": x.when.astimezone(place.tz), "rocket": x.rocket,
                 "mission": x.mission, "where": x.place}
            a.add(self.line(r, "launch_exact" if x.exact else "launch_day", d))
            if x.crewed:
                a.add(self.line(r, "launch_crewed", {}))
        for x in spacenews.happenings(self.news_dir(), now, get) or []:
            a.add(self.line(r, "happening", {"day": x.when.astimezone(place.tz).date(), "name": x.name}))
        return a.add(self.line(r, "news_source", {}))

    def people_answer(self, place, now, r) -> Answer:
        a = Answer(r.pair("title_people")[1], place.name)
        if not self.settings.get("space_news", False):
            return a.add(self.line(r, "news_off", {}))
        found = spacenews.people(self.news_dir(), getattr(self, "news_get", None))
        if found is None:
            return a.add(self.line(r, "news_no_net", {}))
        a.add(self.line(r, "people_count", {"n": len(found)}))
        for station in ("iss", "tiangong"):
            names = [p.name for p in found if p.station == station]
            if names:
                a.add(self.line(r, f"people_{station}", {"names": r.join(names)}))
        return a.add(self.line(r, "news_source", {}))

    def live_answer(self, place, now, r) -> Answer:
        a = Answer(r.pair("title_live")[1], place.name)
        if not self.settings.get("space_news", False):
            return a.add(self.line(r, "news_off", {}))
        get = getattr(self, "news_get", None)
        ls = spacenews.launches(self.news_dir(), now, get, n=10)
        hs = spacenews.happenings(self.news_dir(), now, get, n=10)
        if ls is None and hs is None:
            return a.add(self.line(r, "news_no_net", {}))
        items = [(x.when, f"{x.rocket} – {x.mission}", x.live) for x in ls or []] + \
                [(x.when, x.name, False) for x in hs or [] if x.video]
        items.sort(key=lambda i: i[0])
        now_live = [i for i in items if i[2]]
        if now_live:
            a.add(self.line(r, "live_now", {"name": now_live[0][1]}))
        nxt = [i for i in items if not i[2]]
        if nxt:
            when = nxt[0][0].astimezone(place.tz)
            a.add(self.line(r, "live_next", {"day": when.date(), "time": when, "name": nxt[0][1]}))
        if not now_live and not nxt:
            a.add(self.line(r, "live_none", {}))
        return a.add(self.line(r, "live_where", {}))

    def probes_answer(self, utterance, place, now, r) -> Answer:
        a = Answer(r.pair("title_probes")[1], place.name)
        said = _norm(utterance)
        asked = [p for p in PROBE_ORDER if self._found(said, f"probe_{p}", self.lang)]
        mars_km = sky.distance_km("mars", now)
        if asked == ["mars"] or (not asked and self._found(said, "name_mars", self.lang)):
            return a.add(self.line(r, "probe_mars", {"dist": self.km_words(mars_km, r),
                                                    "light": spacenews.light_time(mars_km)}))
        if not self.settings.get("probes", False):
            a.add(self.line(r, "probes_off", {}))
            return a.add(self.line(r, "probe_mars", {"dist": self.km_words(mars_km, r),
                                                    "light": spacenews.light_time(mars_km)}))
        dist = spacenews.probes(self.news_dir(), now, getattr(self, "probes_get", None))
        if dist is None:
            return a.add(self.line(r, "probes_no_net", {}))
        for p in (asked or PROBE_ORDER[:4]):
            if p == "mars":
                continue
            if p in dist:
                a.add(self.line(r, f"probe_{p}_what", {}))
                a.add(self.line(r, "probe_where", {"probe": r.line(f"probe_name_{p}"),
                                                   "dist": self.km_words(dist[p], r),
                                                   "light": spacenews.light_time(dist[p])}))
        if not asked:
            a.add(self.line(r, "probes_more", {}))
        return a.add(self.line(r, "probes_source", {}))

    # the International Space Station – off until turned on: it needs the network
    def iss_answer(self, place, now, r) -> Answer:
        a = Answer(r.pair("title_iss")[1], place.name)
        if not self.settings.get("iss", False):
            return a.add(self.line(r, "iss_off", {}))
        tle = iss.fetch(self.iss_dir(), get=getattr(self, "iss_get", None))
        if not tle:
            return a.add(self.line(r, "iss_no_orbit", {}))
        found = iss.passes(tle, place, now, days=ISS_DAYS)
        if not found:
            return a.add(self.line(r, "iss_none", {"days": ISS_DAYS}))
        p = found[0]
        data = {"day": p.start.date(), "time": p.start, "from_dir": sky.direction(p.start_az),
                "to_dir": sky.direction(p.end_az), "height": sky.height(p.max_alt),
                "length": dt.timedelta(minutes=max(1, round((p.end - p.start).total_seconds() / 60)))}
        a.add(self.line(r, "iss_pass", data))
        a.add(self.line(r, "iss_path", data))
        a.add(self.line(r, "iss_look", data))
        if len(found) == 2:
            a.add(self.line(r, "iss_one_more", {"days": ISS_DAYS}))
        elif len(found) > 2:
            a.add(self.line(r, "iss_more", {"n": len(found) - 1, "days": ISS_DAYS}))
        return a

    def iss_dir(self) -> str:
        """Where the orbit is kept: the skill's own folder on the device."""
        try:
            return self.file_system.path
        except Exception:  # noqa: BLE001 – no file system (tests): a temporary folder
            import tempfile
            return tempfile.gettempdir()

    # eclipses
    def eclipse_explained(self, kind, r) -> Answer:
        """"What is a solar eclipse?" – told in the lesson's own words and drawn while it is said."""
        def drawn(scene):
            return {"kind": "eclipse", "scene": scene}
        bodies = {"q_eclipse_sun": ("sun",), "q_eclipse_moon": ("moon",)}.get(kind, ("sun", "moon"))
        a = Answer(r.pair("title_eclipse")[1], drawing=drawn(f"line_{bodies[0]}"))
        a.kind, a.conf = kind, CONF
        a.add(r.pair("talk_eclipses_1"))
        for body in bodies:
            a.add(r.pair("talk_eclipses_3" if body == "sun" else "talk_eclipses_2"), drawn(f"seen_{body}"))
        a.add(r.pair(f"eclipse_{bodies[0]}_safe"), drawn("glasses" if bodies[0] == "sun" else "seen_moon"))
        return a

    def eclipse_answer(self, kind, place, now, r) -> Answer:
        a = Answer(r.pair("title_eclipse")[1], place.name)
        found = []
        if kind in ("q_eclipse", "q_eclipse_moon"):
            found.append(sky.next_lunar(place, now) or ("moon", None))
        if kind in ("q_eclipse", "q_eclipse_sun"):
            found.append(sky.next_solar(place, now) or ("sun", None))
        real = sorted([e for e in found if isinstance(e, sky.Eclipse)], key=lambda e: e.peak)
        for body, _ in [e for e in found if not isinstance(e, sky.Eclipse)]:
            a.add(self.line(r, f"eclipse_{body}_none", {"years": 6 if body == "moon" else 12}))
        for i, e in enumerate(real):
            data = {"day": e.peak.date(), "time": self.about(e.peak),
                    "pct": int(round((e.obscuration or 0) * 100 / 5) * 5)}
            key = f"eclipse_{e.body}_{e.kind}" + ("_then" if i else "")
            if not r.has(key):
                key = f"eclipse_{e.body}_{e.kind}"
            a.add(self.line(r, key, data))
            a.add(self.line(r, f"eclipse_{e.body}_safe", {}))
        return a

    def handle_sky(self, message):
        utterance = message.data.get("utterance", "")
        kind = self.what(utterance)
        if not kind:
            # the intent knew it was about the sky, the phrases didn't: tonight's sky
            kind = {"sun": "q_sunset", "moon": "q_moon", "planets": "q_planets", "meteors": "q_meteors",
                    "eclipse": "q_eclipse", "map": "q_map", "sign": "q_sun_sign", "iss": "q_iss",
                    "events": "q_events", "launches": "q_launches", "people": "q_people", "live": "q_live",
                    "probes": "q_probes"}.get(
                message.msg_type.split(":")[-1].split(".")[0], "q_tonight")
        self.say_answer(self.sky_answer(utterance, kind))

    def then_map(self, data: dict):
        """Yes to "shall I show it on the star map?" – from an intent or common query."""
        self.say_answer(self.sky_answer("", "q_map"))

    def draw_board(self, b):
        # the star map is the teacher's own board (the text on its right); the rest is teacher-core's
        return board.svg(b)

    # ---- OVOS' common query: the same answer, said the same way ----------------------------
    def answer_question(self, utterance: str):
        return self.sky_answer(utterance)

    # ---- the lessons: talks (milestone 3) -----------------------------------------------
    def say_value(self, value, field, lang):
        """Choices are said by their own words (opt_<choice>), planets by their
        names; the rest as the sky answers say them."""
        if field in ("first", "second", "third", "answer") and isinstance(value, str):
            words = self._words(lang)
            for key in ("opt_" + value, "name_" + value):
                if words.has(key):
                    return words.line(key)
        return self._sky_value(value, field, lang)

    def parse_answer(self, utterance, problem, lang):
        """One of the choices, by its own words or a planet's name – the
        longest phrase wins; a number for "how old on Mars"."""
        if problem is None or problem.kind != CHOICE:
            return default_parse(utterance, problem, lang)
        said = _norm(utterance)
        found = sorted(((max(self._found(said, "opt_" + str(c), lang), self._found(said, "name_" + str(c), lang)), c)
                        for c in problem.choices), key=lambda x: -x[0])
        if found[0][0] and found[0][0] != found[1][0]:
            return found[0][1]
        number = default_parse(utterance, None, lang)
        return number if number in problem.choices else None

    def _covered(self, learner: dict) -> dict:
        return (learner or {}).get("teachers", {}).get(self.teacher_id, {})

    def choose(self, learner: dict):
        """No topic asked for: the first of the learner's level not gone through
        yet, else the first of the level."""
        mine = ORDER[level_for(learner.get("grade"))]
        done = self._covered(learner)
        left = [t for t in mine if t not in done]
        return (left or mine)[0], None, "lesson"

    def talk_questions(self, eid: str, learner: dict):
        """An engine's questions for one talk: ASK of them, from the learner's level."""
        if eid not in ASK:
            return None
        e = self.engines[eid]
        lvl = level_of(e, learner.get("grade"))
        rng = random.Random()
        items = rng.sample(lvl.params["questions"], min(ASK[eid], len(lvl.params["questions"])))
        return [e.problem(i, rng) for i in items]

    def before_talk(self, topic: str):
        """A NASA picture before the talk, when the topic has one and there is a
        screen – credited on the screen (pictures/CREDITS.md)."""
        pid = PICTURES.get(topic)
        if not pid or not self.has_screen():
            return
        r = self._teacher().renderer
        caption = r.line(f"picture_{pid}")
        title = r.line(f"topic_{topic}")
        self.show_board({"title": title[:1].upper() + title[1:], "lines": [caption], "current": caption,
                         "drawing": {"kind": "picture", "path": join(dirname(__file__), "pictures", f"{pid}.jpg"),
                                     "credit": r.line("picture_by", {"credit": PICTURE_CREDITS[pid]})}})
        self.say(caption)

    # ---- the starry sky as a calm screen ------------------------------------------------------
    def calm_board(self, place) -> dict:
        m = starmap.make(place, self.now(place), max_mag=5.5)
        sky_data = {"stars": m.stars, "moon": m.moon[:3] if m.moon else None, "south": place.lat < 0,
                    "planets": [[x, y, "", starmap.COLOURS[p]] for x, y, p, *_ in m.planets]}
        return {"title": "", "lines": [], "drawing": {"kind": "full", "svg": board.calm_svg(sky_data)}}

    def handle_calm(self, message):
        r = self._teacher().renderer
        place = self.sky_place()
        if place is None:
            self.say_answer(self.no_place(r))
            return
        if not self.has_screen():
            self._say("calm_no_screen")
            return
        self.show_repeating(lambda: self.calm_board(place), every=CALM_EVERY, for_at_most=CALM_FOR,
                            name="space_calm")
        self._say("calm_start")

    def _talk(self, message):
        learner = self._learner()
        if not learner:
            return
        utterance = message.data.get("utterance", "")
        topic = message.data.get("topic") or ""
        eid = self.engine_for(topic, learner) if topic else None
        eid = eid or self.engine_for(utterance, learner)
        if topic and not eid:
            self._say("topic_unknown", {"topics": self._topics()})
            return
        eid = eid or self.choose(learner)[0]
        self.start_talk(learner, eid, questions=self.talk_questions(eid, learner))

    def handle_lesson(self, message):
        self._talk(message)

    def handle_explain(self, message):
        self._talk(message)

    def handle_quick(self, message):
        self._talk(message)

    def handle_quiz(self, message):
        self._talk(message)

    # ---- what a grown-up sees: only the topics gone through ------------------------------
    def section(self, learner) -> dict:
        r = self._teacher().renderer
        done = self._covered(learner)
        topics = [{"title": r.line(f"topic_{t}"), "step": 1, "steps": 1, "full": True,
                   "last_seen": done[t].get("covered_at")} for t in TOPICS if t in done]
        return {"teacher": self.teacher_id, "title": r.line("subject"), "made": int(time.time()),
                "grade": learner.get("grade"), "topics": topics}

    def handle_progress(self, message):
        learner = self._learner(ask=False)
        if not learner:
            self._say("progress_nobody")
            return
        r = self._teacher().renderer
        done = [r.line(f"topic_{t}") for t in TOPICS if t in self._covered(learner)]
        if not done:
            self._say("progress_none", {"name": learner["name"]})
            return
        self._say("progress_talked", {"name": learner["name"], "topics": r.join(done)})

    def handle_panel_learners(self, message):
        r = self._teacher().renderer
        rows = []
        for name in self.progress.names():
            ln = self.progress.learner(name)
            done = [r.line(f"topic_{t}") for t in TOPICS if t in self._covered(ln)]
            rows.append({"name": ln["name"], "grade": r.line(f'grade_{ln["grade"]}'), "topics": ", ".join(done),
                         "totals": ""})
        self.bus.emit(message.response({"items": rows}))

    def handle_panel_report(self, message):
        # one PDF: the same section the staff room shows – the topics gone through
        import base64
        r = self._teacher().renderer
        name = (message.data or {}).get("name")
        names = [name] if name else self.progress.names()
        learners = [ln for ln in (self.progress.learner(n) for n in names) if ln]
        data = report.staffroom_pdf([{**ln, "sections": {self.teacher_id: self.section(ln)}}
                                     for ln in learners], r)
        file = "-".join(x for x in (r.line("subject"), learners[0]["name"] if name and learners else "") if x)
        self.bus.emit(message.response({"pdf": base64.b64encode(data).decode("ascii"), "file": file or "report"}))


__all__ = ["SpaceTeacherSkill"]
