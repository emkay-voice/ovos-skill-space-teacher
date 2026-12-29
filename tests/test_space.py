"""The Space Teacher: the sky worked out right, the questions heard, the
answers said in every language – and never an answer for the wrong place."""
import datetime as dt
import json
import os
import re
from os.path import dirname, join
from zoneinfo import ZoneInfo

import pytest
from ovos_bus_client.message import Message
from ovos_teacher_core.testing import check_locale
from ovos_utils.fakebus import FakeBus

from ovos_skill_space_teacher import SpaceTeacherSkill, board, sky

ROOT = dirname(dirname(__file__))
LOCALE = join(ROOT, "locale")
LANGS = ["da-DK"] + sorted(d for d in os.listdir(LOCALE) if d != "da-DK")
OWN = ["da-DK", "en-US"]
CPH = ZoneInfo("Europe/Copenhagen")
KVISTGAARD = sky.Place(56.0015, 12.4986, CPH, "Kvistgård")


def pack(lang):
    with open(join(LOCALE, lang, "teacher.json"), encoding="utf-8") as f:
        return json.load(f)


# ---- the sky, checked against what almanacs say ------------------------------------

def test_sun_in_kvistgaard_in_december():
    d = sky.sun_day(KVISTGAARD, dt.date(2026, 12, 10))
    assert (d.rise.hour, d.set.hour) == (8, 15)
    assert 7 * 60 < d.length.total_seconds() / 60 < 7 * 60 + 15


def test_midnight_sun_and_polar_night_far_north():
    tromso = sky.Place(69.65, 18.96, ZoneInfo("Europe/Oslo"))
    assert sky.sun_day(tromso, dt.date(2026, 12, 21)).kind == "down"
    assert sky.sun_day(tromso, dt.date(2026, 6, 21)).kind == "up"
    assert sky.night(tromso, dt.datetime(2026, 6, 21, 22, tzinfo=tromso.tz)) is None


def test_full_moon_christmas_2026():
    # full moon 24 December 2026, 01:28 UTC
    full = sky.next_phase(dt.datetime(2026, 12, 10, tzinfo=CPH), 180, dt.timezone.utc)
    assert full.date() == dt.date(2026, 12, 24) and abs(full.hour * 60 + full.minute - 88) <= 3


def test_moon_phases():
    assert sky.moon_now(dt.datetime(2026, 12, 24, 2, 28, tzinfo=CPH)).phase == "full"
    m = sky.moon_now(dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH))
    assert m.phase == "waxing_crescent" and m.waxing and m.lit < 10


def test_planets_tonight_in_kvistgaard():
    n = sky.night(KVISTGAARD, dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH))
    seen = {s.planet: s for s in sky.planets(KVISTGAARD, n)}
    assert set(seen) == {"venus", "mars", "jupiter", "saturn"}
    assert seen["saturn"].kind == "evening" and sky.direction(seen["saturn"].first_az) == "sw"
    assert seen["venus"].kind == "morning" and seen["venus"].mag < -4
    assert sky.why_not("mercury", n.start) == "sun"


def test_eclipses_seen_from_denmark():
    now = dt.datetime(2026, 12, 10, tzinfo=CPH)
    sun = sky.next_solar(KVISTGAARD, now)
    assert sun.peak.date() == dt.date(2027, 8, 2) and sun.kind == "partial" and 0.15 < sun.obscuration < 0.35
    moon = sky.next_lunar(KVISTGAARD, now)
    assert moon.peak.date() == dt.date(2028, 1, 12) and moon.kind == "partial"


def test_geminids_in_december():
    sh = sky.next_shower(KVISTGAARD, dt.date(2026, 12, 10))
    assert sh.shower.id == "geminids" and sh.peak == dt.date(2026, 12, 14) and sh.active_now


def test_a_tonight_is_quick_enough_for_a_small_device():
    import time
    t = time.time()
    n = sky.night(KVISTGAARD, dt.datetime(2026, 12, 10, 18, tzinfo=CPH))
    sky.planets(KVISTGAARD, n)
    sky.moon_night(KVISTGAARD, n)
    sky.next_lunar(KVISTGAARD, n.start)
    sky.next_solar(KVISTGAARD, n.start)
    assert time.time() - t < 2


# ---- the skill on a fake bus --------------------------------------------------------

def loc(name="Kvistgård", lat=56.0015, lon=12.4986, tz="Europe/Copenhagen", country="DK", region="84"):
    return {"city": {"name": name, "state": {"code": region, "country": {"code": country}}},
            "coordinate": {"latitude": lat, "longitude": lon}, "timezone": {"code": tz}}


OVOS_DEFAULT = {"city": {"name": "Lawrence", "state": {"code": "KS", "country": {"code": "US"}}},
                "coordinate": {"latitude": 38.971669, "longitude": -95.23525}, "timezone": {"code": "America/Chicago"}}


@pytest.fixture
def skill(tmp_path, monkeypatch):
    SpaceTeacherSkill.__del__ = lambda self: None
    state = {"lang": "da-DK", "loc": loc()}
    monkeypatch.setattr(SpaceTeacherSkill, "lang", property(lambda self: state["lang"]))
    monkeypatch.setattr(SpaceTeacherSkill, "location", property(lambda self: state["loc"]))
    s = SpaceTeacherSkill(bus=FakeBus(), skill_id="ovos-skill-space-teacher.test")
    s.settings["learners_file"] = str(tmp_path / "learners.json")
    s.initialize()
    s.clock = dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH)
    s.state, s.said, s.boards = state, [], []
    s.say = lambda text, *a, **k: s.said.append(text)
    s.speak = lambda text, *a, **k: s.said.append(text)
    s.show_board = lambda b: s.boards.append(b)
    s.answers = []

    def get_response(dialog=None, *a, **k):
        s.said.append(dialog)
        return s.answers.pop(0) if s.answers else None
    s.get_response = get_response
    s.wait_for_answer = lambda: s.answers.pop(0) if s.answers else None
    s.gui = None
    s.ask_yesno = lambda prompt, *a, **k: (s.said.append(prompt), s.answers.pop(0) if s.answers else "no")[1]
    yield s
    s.shutdown()


QUESTIONS = {
    "da-DK": {"hvad kan jeg se på himlen i aften": "q_tonight", "hvornår går solen ned": "q_sunset",
              "hvornår står solen op i morgen": "q_sunrise", "hvor lang er dagen i dag": "q_daylength",
              "hvilken fase er månen i": "q_moon_phase", "hvornår er det fuldmåne": "q_full_moon",
              "hvornår er der nymåne": "q_new_moon", "hvor er månen i aften": "q_moon",
              "hvilke planeter kan jeg se i aften": "q_planets", "kan jeg se jupiter i aften": "planet:jupiter",
              "hvor er venus": "planet:venus", "hvornår er der stjerneskud": "q_meteors",
              "hvornår er perseiderne": "q_meteors", "hvornår er den næste formørkelse": "q_eclipse",
              "hvornår er der solformørkelse": "q_eclipse_sun", "hvornår er den næste måneformørkelse": "q_eclipse_moon",
              "vis mig stjernekortet": "q_map", "hvilke stjernebilleder kan jeg se": "q_map",
              "hvad er mit stjernetegn": "q_sun_sign", "hvor står solen blandt stjernerne": "q_sun_sign",
              "hvad sker der på himlen den næste tid": "q_events", "hvem er i rummet lige nu": "q_people",
              "hvornår er den næste raketopsendelse": "q_launches", "hvad sender nasa tv": "q_live",
              "hvor er voyager 1": "q_probes", "hvor langt er der til mars": "q_probes",
              "hvordan bliver vejret i morgen": None, "hvad er klokken": None},
    "en-US": {"what can I see in the sky tonight": "q_tonight", "when does the sun set": "q_sunset",
              "when is sunrise tomorrow": "q_sunrise", "what phase is the moon in": "q_moon_phase",
              "when is the next full moon": "q_full_moon", "which planets can I see tonight": "q_planets",
              "can I see Saturn tonight": "planet:saturn", "when are there shooting stars": "q_meteors",
              "when is the next solar eclipse": "q_eclipse_sun", "what is the next eclipse": "q_eclipse", "when is the next lunar eclipse": "q_eclipse_moon",
              "what is my star sign": "q_sun_sign", "when can I see the space station": "q_iss",
              "who is in space right now": "q_people", "when is the next rocket launch": "q_launches",
              "what's on nasa tv": "q_live", "where is voyager 1": "q_probes",
              "what's the weather like tomorrow": None, "what time is it": None},
}


@pytest.mark.parametrize("lang", OWN)
def test_the_questions_are_heard(skill, lang):
    skill.state["lang"] = lang
    for q, kind in QUESTIONS[lang].items():
        assert skill.what(q) == kind, (lang, q)


@pytest.mark.parametrize("lang", LANGS)
def test_every_question_is_answered_in_every_language(skill, lang):
    skill.state["lang"] = lang
    kinds = ["q_tonight", "q_sunset", "q_sunrise", "q_daylength", "q_moon_phase", "q_moon", "q_full_moon",
             "q_new_moon", "q_planets", "planet:jupiter", "planet:mercury", "planet:uranus", "planet:earth",
             "q_meteors", "q_eclipse", "q_eclipse_sun", "q_eclipse_moon", "q_map", "q_sun_sign", "q_iss"]
    for at in (dt.datetime(2026, 12, 10, 12, tzinfo=CPH), dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH),
               dt.datetime(2026, 12, 24, 3, tzinfo=CPH), dt.datetime(2027, 6, 21, 23, tzinfo=CPH)):
        skill.clock = at
        for kind in kinds:
            a = skill.sky_answer("", kind)
            assert a.lines, (lang, kind)
            for said, written in a.lines:
                assert said.strip() and written.strip(), (lang, kind)
                assert "{" not in said and "}" not in written, (lang, kind, said)
            assert board.svg(a.board()).startswith("<svg")


def test_far_north_and_south(skill):
    skill.state["loc"] = loc("Tromsø", 69.65, 18.96, "Europe/Oslo", "NO", "55")
    skill.clock = dt.datetime(2026, 12, 21, 12, tzinfo=ZoneInfo("Europe/Oslo"))
    assert "mørketid" in skill.sky_answer("hvornår står solen op").said
    skill.state["loc"] = loc("Sydney", -33.87, 151.21, "Australia/Sydney", "AU", "NSW")
    skill.clock = dt.datetime(2026, 12, 19, 21, tzinfo=ZoneInfo("Australia/Sydney"))
    a = skill.sky_answer("hvilken fase er månen i")
    assert a.drawing["kind"] == "svg" and "scale(-1 1)" in a.drawing["svg"]
    assert board.svg(a.board()).startswith("<svg")


@pytest.mark.parametrize("where", [{}, OVOS_DEFAULT, {"city": {"name": "Somewhere"}}])
def test_never_an_answer_for_the_wrong_place(skill, where):
    skill.state["loc"] = where
    for lang in OWN:
        skill.state["lang"] = lang
        a = skill.sky_answer("", "q_tonight")
        assert [s for s, _ in a.lines] == [skill._teacher().renderer.line("no_place")]


def test_kvistgaard_tonight_in_danish(skill):
    said = skill.sky_answer("hvad kan jeg se på himlen i aften").said
    for part in ("Saturn står halvt oppe mod sydvest lige nu", "Jupiter kommer op mod øst",
                 "Venus er først oppe sidst på natten", "geminiderne er bedst natten til mandag den fjortende december",
                 "skyerne kan jeg ikke se"):
        assert part in said, part
    # in the order the planets show up
    assert said.index("Saturn") < said.index("Jupiter") < said.index("Mars") < said.index("Venus")


def test_times_said_and_written(skill):
    # teacher-core's words, the way the answers use them
    from ovos_teacher_core.speech import FullDate, time_value
    r = skill._teacher().renderer
    t = dt.datetime(2026, 12, 10, 15, 35, 40, tzinfo=CPH)
    c = time_value(r, t)
    assert (c.said, c.written) == ("15 36", "15.36")
    c = time_value(r, dt.datetime(2026, 12, 10, 8, 5, tzinfo=CPH))
    assert (c.said, c.written) == ("8 nul 5", "8.05")
    skill.state["lang"] = "en-US"
    r = skill._teacher().renderer
    c = time_value(r, t)
    assert (c.said, c.written) == ("3:36 PM", "3:36 PM")
    d = time_value(r, FullDate(dt.date(2026, 12, 14), year=False))
    assert (d.said, d.written) == ("Monday, December fourteenth", "Monday, December 14")


@pytest.mark.parametrize("lang", LANGS)
def test_what_an_eclipse_is_is_explained_and_drawn(skill, lang):
    """"What is a solar eclipse?" is not "when is the next one?" – and needs no place."""
    import xml.etree.ElementTree as ET
    from pathlib import Path
    skill.state["lang"] = lang
    skill.sky_place = lambda: None
    golden = Path(__file__).parents[1] / "test" / "end2end" / f"golden_utterances_{lang}.jsonl"
    asked = [json.loads(x)["utterance"] for x in golden.read_text(encoding="utf-8").splitlines() if x.strip()][-2:]
    r = skill._teacher().renderer
    for q, kind, line in zip(asked, ("q_eclipse_sun", "q_eclipse_moon"), ("talk_eclipses_3", "talk_eclipses_2")):
        a = skill.answer_question(q)
        assert a.kind == kind and a.lines[1][0] == r.line(line), (lang, q)
        for i in range(len(a.lines)):
            svg = skill.draw_board(json.loads(json.dumps(a.board(i))))
            assert svg.startswith("<svg") and "<animate" in svg or "glasses" == a.drawing_at(i)["scene"]
            ET.fromstring(svg)
    assert skill.answer_question(asked[0]).lines[-1][0] == r.line("eclipse_sun_safe")


def test_the_eclipse_of_the_sun_always_warns_about_looking(skill):
    for lang in LANGS:
        skill.state["lang"] = lang
        lines = [s for s, _ in skill.sky_answer("", "q_eclipse_sun").lines]
        assert lines[-1] == skill._teacher().renderer.line("eclipse_sun_safe"), lang


def test_common_query(skill):
    a = skill.answer_question("hvornår er det fuldmåne")
    assert a.conf >= 0.9 and "24." in " ".join(w for _, w in a.lines)
    assert skill.answer_question("hvem var H.C. Andersen") is None
    data = skill.quick_answer("hvornår er det fuldmåne")
    msg = Message("question:action", {"skill_id": skill.skill_id, "callback_data": data})
    skill.handle_question_action(msg)
    assert skill.boards and skill.said == [s for s, _ in a.lines]


def test_intents(skill):
    skill.handle_sky(Message("ovos-skill-space-teacher.test:tonight.intent",
                             {"utterance": "hvad kan jeg se på himlen i aften"}))
    assert len(skill.said) == len(skill.boards) + 1 > 5     # and "vil du se det på stjernekortet?"
    skill.said.clear()
    skill.handle_sky(Message("ovos-skill-space-teacher.test:moon.intent", {"utterance": "månen"}))
    assert skill.said and "Månen" in skill.said[0]


# ---- the lessons (milestone 3) ------------------------------------------------------------

def _talk(skill, topic, answers):
    skill.answers = list(answers)
    skill.handle_lesson(Message("x", {"utterance": f"lær mig om {topic}", "topic": topic}))
    return " ".join(t for t in skill.said if t)


def test_the_engines_and_their_texts():
    from ovos_teacher_core.testing import check_dialogs, check_engine
    from ovos_skill_space_teacher.engines import all_engines
    for e in all_engines():
        assert check_engine(e, seeds=30) == [], e.id
    assert check_dialogs(all_engines(), LOCALE, LANGS) == []


def test_a_talk_keeps_only_that_it_was_gone_through(skill, tmp_path):
    text = _talk(skill, "månens faser", ["jeg hedder Sofie", "jeg er seks år", "den første", "ved ikke"])
    assert "Månen lyser ikke selv" in text and "29 en halv dag" in text
    data = json.loads((tmp_path / "learners.json").read_text(encoding="utf-8"))
    mine = data["learners"]["sofie"]["teachers"]["space"]
    assert list(mine) == ["moon_phases"] and list(mine["moon_phases"]) == ["covered_at"]


def test_which_planet_hears_the_planets(skill):
    text = _talk(skill, "hvilken planet", ["jeg hedder Ida", "jeg er syv år", "den første", "den anden", "den tredje",
                                                   "den første"])
    assert text.count("Det er ") >= 4 and "Tak fordi du talte med mig, Ida" in text


def test_how_big_with_numbers_and_mars_age(skill):
    from ovos_skill_space_teacher.engines import HowBig
    import random
    p = HowBig().problem("mars_age", random.Random(3))
    assert p.answer == round(p.data["age"] / 1.88) and p.answer in p.choices
    assert skill.parse_answer(f"omkring {p.answer}", p, "da-DK") == p.answer
    # one question: a talk asks its questions in an order of its own
    skill.talk_questions = lambda eid, learner: [HowBig().problem("earths_in_sun", random.Random(1))]
    text = _talk(skill, "hvor stort", ["jeg hedder Ida", "jeg er syv år", "en million"])
    assert "Ja, det er rigtigt" in text and "Solen er 109 gange så bred som Jorden" in text


def test_the_first_lesson_is_day_and_night_for_the_youngest(skill):
    learner = {"name": "Bo", "grade": "p4"}
    assert skill.choose(learner)[0] == "day_night"
    assert skill.choose({"name": "Liv", "grade": "g5"})[0] == "solar_system"


# ---- the texts ------------------------------------------------------------------------

def test_every_language_has_the_same_texts():
    assert check_locale(LOCALE, LANGS) == []
    keys = set(pack("da-DK"))
    for lang in LANGS:
        assert {k for k in pack(lang) if not k.startswith("_")} == keys, lang


def test_every_question_word_list_in_every_language():
    names = set(os.listdir(join(LOCALE, "da-DK")))
    for lang in LANGS:
        assert set(os.listdir(join(LOCALE, lang))) == names, lang


# ---- licences: nothing share-alike in the Apache code ----------------------------------

def test_no_share_alike_data_in_the_package():
    for dirpath, _, files in os.walk(ROOT):
        if any(p in dirpath for p in (".git", ".venv", "node_modules", "build", "dist")):
            continue
        for f in files:
            low = f.lower()
            assert not re.search(r"hyg|openngc|ngc\.csv|stellarium", low), join(dirpath, f)


@pytest.mark.parametrize("lang", LANGS)
def test_the_golden_utterances_are_understood(skill, lang):
    """Every sentence the routing test sends here is also read right by the teacher itself."""
    skill.state["lang"] = lang
    with open(join(ROOT, "test", "end2end", f"golden_utterances_{lang}.jsonl"), encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    assert rows
    for row in rows:
        if row["intent_label"] in ("lesson.intent", "progress.intent", "find.intent", "calm.intent"):
            # lessons are intents, not questions about the sky: the sentence is in the intent file
            with open(join(ROOT, "locale", lang, row["intent_label"]), encoding="utf-8") as f:
                assert row["utterance"] in [line.strip().lower() for line in f], (lang, row["utterance"])
        else:
            assert skill.what(row["utterance"]), (lang, row["utterance"])


# ---- the star map (milestone 2) --------------------------------------------------------

def test_the_constellation_figures_are_real_stars_in_their_own_constellation():
    import astronomy as ae
    from ovos_skill_space_teacher import constellations as C, starmap
    stars = starmap.by_bayer()
    for abbr, lines in C.LINES.items():
        for a, b in lines:
            for name in (C.resolve(abbr, a), C.resolve(abbr, b)):
                assert name in stars, name
                s = stars[name]
                assert ae.Constellation(s[1] / 15, s[2]).symbol == name.split()[1], name
    for bayer in C.STARS:
        assert bayer in stars, bayer


def test_the_star_map_over_kvistgaard(skill):
    from ovos_skill_space_teacher import starmap
    m = starmap.make(KVISTGAARD, dt.datetime(2026, 12, 10, 21, 30, tzinfo=CPH))
    assert len(m.stars) > 600 and m.lines
    assert {"UMa", "Ori", "Cas"} <= set(m.figures)
    assert sky.direction(m.figures["Ori"][1]) in ("e", "se")
    assert {p[2] for p in m.planets} >= {"jupiter", "saturn"}
    assert all(x * x + y * y <= 1.0001 for x, y, _ in m.stars)
    skill.clock = dt.datetime(2026, 12, 10, 21, 30, tzinfo=CPH)
    a = skill.sky_answer("vis mig stjernekortet")
    said = a.said
    assert "Kig efter Store Bjørn" in said and "Orion" in said and "Jupiter er den klare prik" in said
    svg = board.svg(a.board())
    assert "Store Bjørn" in svg and 'clip-path="url(#sky)"' in svg


def test_the_map_is_of_tonight_in_daylight(skill):
    skill.clock = dt.datetime(2026, 12, 10, 12, 0, tzinfo=CPH)
    said = skill.sky_answer("", "q_map").said
    assert "i aften klokken 16 15" in said or "i aften klokken 16" in said


def test_the_map_is_offered_after_tonight(skill):
    skill.answers = ["yes"]
    skill.handle_sky(Message("x:tonight.intent", {"utterance": "hvad kan jeg se på himlen i aften"}))
    r = skill._teacher().renderer
    assert r.line("qa_offer_map") in skill.said
    assert skill.boards[-1]["drawing"]["kind"] == "map"
    a = skill.answer_question("hvilke planeter kan jeg se i aften")
    assert a.offer == "qa_offer_map" and a.then == "map"
    assert skill.answer_question("hvornår går solen ned").offer is None


def test_which_constellation_a_planet_is_in(skill):
    said = skill.sky_answer("kan jeg se jupiter i aften").said
    assert "står Jupiter i stjernebilledet" in said


# ---- levels 3 and 4, star signs, myth or fact, go out and find it (milestone 4) ----------

def test_where_the_sun_is_and_the_calendars_star_sign():
    # 10 December: the Sun is in Ophiuchus, the calendar says Sagittarius
    s = sky.sun_sign(dt.datetime(2026, 12, 10, 12, tzinfo=dt.timezone.utc))
    assert (s.constellation, s.sign) == ("Oph", "Sgr") and not s.same
    s = sky.sun_sign(dt.datetime(2026, 3, 25, 12, tzinfo=dt.timezone.utc))
    assert (s.constellation, s.sign) == ("Psc", "Ari")


@pytest.mark.parametrize("lang", OWN)
def test_the_star_sign_answer_says_astrology_isnt_science(skill, lang):
    skill.state["lang"] = lang
    q = {"da-DK": "hvad er mit stjernetegn", "en-US": "what is my star sign"}[lang]
    a = skill.sky_answer(q)
    assert a.kind == "q_sun_sign"
    said = a.said
    assert {"da-DK": "Slangebæreren", "en-US": "Ophiuchus"}[lang] in said
    assert {"da-DK": "ikke videnskab", "en-US": "isn't science"}[lang] in said
    assert a.lines[-1] == skill._teacher().renderer.pair("sign_astrology")


def test_the_star_sign_answer_needs_no_place(skill):
    skill.state["loc"] = {}
    assert "Slangebæreren" in skill.sky_answer("hvilket stjernebillede står solen i").said


def test_go_out_and_find_it(skill):
    when, found = skill.find_targets(KVISTGAARD, skill.clock)
    kinds = [k for k, *_ in found]
    assert "planet" in kinds and "figure" in kinds
    skill.answers = ["yes", "no", "yes"]
    skill.handle_find(Message("x", {"utterance": "hvad kan jeg finde på himlen i aften"}))
    text = " ".join(t for t in skill.said if t)
    assert "Godt gået" in text and "God fornøjelse derude" in text


def test_go_out_and_find_it_needs_a_place(skill):
    skill.state["loc"] = {}
    skill.handle_find(Message("x", {"utterance": "lad os gå ud og finde noget på himlen"}))
    assert any("Jeg ved ikke, hvor du er" in t for t in skill.said if t)


def test_the_levels_by_grade():
    from ovos_skill_space_teacher.engines import level_for, level_of, MythFact
    assert [level_for(g) for g in ("p4", "g2", "g3", "g6", "g7", "g10", "a")] == [1, 1, 2, 2, 3, 3, 4]
    assert level_of(MythFact(), "g4").id == "level_2" and level_of(MythFact(), "g8").id == "level_3"
    assert level_of(MythFact(), "a").id == "level_3"


def test_the_first_lessons_for_teenagers_and_grown_ups(skill):
    assert skill.choose({"name": "Asta", "grade": "g8"})[0] == "star_lives"
    assert skill.choose({"name": "Kim", "grade": "a"})[0] == "sky_coordinates"


def test_myth_or_fact(skill):
    text = _talk(skill, "myte eller fakta", ["jeg hedder Ida", "jeg er ti år", "myte", "fakta", "myte", "fakta"])
    assert "myte eller fakta" in text.lower() and "Tak fordi du talte med mig, Ida" in text


def test_black_holes_for_a_teenager(skill):
    text = _talk(skill, "sorte huller", ["jeg hedder Asta", "jeg er fjorten år", "nej", "skyggen"])
    assert "begivenhedshorisonten" in text and "Event Horizon Telescope" in text


# ---- NASA pictures and the calm starry screen -----------------------------------------

def test_the_pictures_are_there_credited_and_shown(skill):
    from ovos_skill_space_teacher import PICTURES, PICTURE_CREDITS
    credits = open(join(ROOT, "pictures", "CREDITS.md"), encoding="utf-8").read()
    for pid in PICTURES.values():
        assert os.path.getsize(join(ROOT, "pictures", f"{pid}.jpg")) < 80_000, pid
        assert f"`{pid}.jpg`" in credits and PICTURE_CREDITS[pid] in credits
        assert PICTURE_CREDITS[pid] in ("NASA", "NASA/JPL", "NASA/JPL-Caltech")    # nothing by a third party
    skill.has_screen = lambda: True
    skill.before_talk("day_night")
    b = skill.boards[-1]
    assert b["drawing"]["kind"] == "picture" and b["drawing"]["credit"] == "Billede: NASA"
    assert "data:image/jpeg;base64," in board.svg(b) and "Apollo 17" in skill.said[-1]


def test_no_picture_without_a_screen(skill):
    skill.has_screen = lambda: False
    skill.before_talk("day_night")
    assert skill.boards == [] and skill.said == []


def test_the_calm_starry_screen(skill):
    skill.has_screen = lambda: True
    skill.handle_calm(Message("x", {"utterance": "vis mig stjernehimlen"}))
    b = skill.boards[-1]
    assert b["drawing"]["kind"] == "full" and b["drawing"]["svg"].count("<circle") > 500
    assert b["drawing"]["svg"].count("<text") == 0 and board.svg(b).count("<text") == 0   # only the sky
    skill._repeat_tick()
    assert len(skill.boards) == 2
    assert skill.stop() and skill._repeating is None


def test_the_calm_screen_needs_a_screen(skill):
    skill.has_screen = lambda: False
    skill.handle_calm(Message("x", {"utterance": "vis mig stjernehimlen"}))
    assert skill.boards == [] and any("skærm" in t for t in skill.said if t)


# ---- the space station (milestone 5): off until turned on, the network only then ----------

def _no_network(url):
    raise AssertionError(f"fetched {url} – the space station is off")


def test_the_space_station_is_off_and_fetches_nothing(skill, monkeypatch):
    from ovos_skill_space_teacher import iss
    monkeypatch.setattr(iss, "fetch", lambda *a, **k: _no_network("anything"))
    a = skill.sky_answer("hvornår kan jeg se rumstationen")
    assert a.kind == "q_iss" and "slået fra" in a.said and "kontrolpanelet" in a.said


def test_the_space_station_when_it_is_on(skill, tmp_path):
    import shutil
    shutil.copy(join(ROOT, "tests", "iss_tle.txt"), tmp_path / "iss_tle.txt")    # fresh: kept, not fetched
    skill.settings["iss"] = True
    skill.iss_dir = lambda: str(tmp_path)
    skill.iss_get = _no_network
    skill.clock = dt.datetime(2026, 12, 10, 12, tzinfo=CPH)
    said = skill.sky_answer("hvornår kan jeg se rumstationen").said
    assert "i morgen" in said and "7 30" in said and "mod syd" in said and "én gang mere" in said and "blinker ikke" in said


def test_the_space_station_without_an_orbit(skill, tmp_path):
    skill.settings["iss"] = True
    skill.iss_dir = lambda: str(tmp_path)
    skill.iss_get = lambda url: (_ for _ in ()).throw(OSError("no network"))
    assert "kunne ikke hente" in skill.sky_answer("hvornår kan jeg se rumstationen").said


def test_the_orbit_is_fetched_at_most_once_a_day(tmp_path):
    from ovos_skill_space_teacher import iss
    text = open(join(ROOT, "tests", "iss_tle.txt"), encoding="ascii").read()
    calls = []
    get = lambda url: (calls.append(url), text)[1]       # noqa: E731
    assert iss.fetch(str(tmp_path), get) and iss.fetch(str(tmp_path), get)
    assert calls == [iss.URL]
    assert iss.URL.startswith("https://celestrak.org/") and "25544" in iss.URL


def test_the_station_is_in_the_earths_shadow_on_the_night_side():
    from ovos_skill_space_teacher import iss
    import astronomy as ae
    when = dt.datetime(2026, 12, 10, 12, tzinfo=dt.timezone.utc)
    s = ae.GeoVector(ae.Body.Sun, sky.to_time(when), True)
    n = (s.x ** 2 + s.y ** 2 + s.z ** 2) ** 0.5
    toward = [6800 * c / n for c in (s.x, s.y, s.z)]
    assert iss._sunlit(toward, when) and not iss._sunlit([-c for c in toward], when)


# ---- what's happening (milestone 6): the sky offline, the news only when turned on ----------

def test_whats_happening_in_the_sky_is_worked_out_offline(skill):
    skill.clock = dt.datetime(2027, 2, 5, 20, tzinfo=CPH)
    a = skill.sky_answer("", "q_events")
    assert "står Jupiter lige over for Solen" in a.said


def test_the_oppositions_in_february_2027():
    from ovos_skill_space_teacher import events
    place = sky.Place(56.0015, 12.4986, CPH, "Kvistgård")
    found = {(e.kind, e.data.get("planet")): e.when.date()
             for e in events.coming(place, dt.datetime(2027, 1, 30, tzinfo=CPH), 31)}
    assert found[("opposition", "jupiter")] == dt.date(2027, 2, 11)
    assert found[("opposition", "mars")] == dt.date(2027, 2, 19)


NOW = dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH)
LL2_LAUNCHES = {"results": [
    {"net": "2026-12-12T14:30:00Z", "net_precision": {"abbrev": "MIN"}, "name": "Falcon 9 Block 5 | Crew-13",
     "rocket": {"configuration": {"name": "Falcon 9"}}, "mission": {"name": "Crew-13", "type": "Human Exploration"},
     "pad": {"location": {"name": "Kennedy Space Center, FL, USA"}}, "webcast_live": False},
    {"net": "2026-12-15T00:00:00Z", "net_precision": {"abbrev": "DAY"}, "name": "Ariane 6 | Galileo",
     "rocket": {"configuration": {"name": "Ariane 6"}}, "mission": {"name": "Galileo L14", "type": "Navigation"},
     "pad": {"location": {"name": "Guiana Space Centre, French Guiana"}}, "webcast_live": False}]}
LL2_EVENTS = {"results": [{"date": "2026-12-11T12:00:00Z", "date_precision": {"abbrev": "HR"},
                           "name": "Rumvandring fra ISS", "type": {"name": "Spacewalk"}, "vid_urls": [{"url": "x"}]}]}
LL2_PEOPLE = {"results": [{"name": "Andreas Mogensen", "agency": {"abbrev": "ESA"}, "type": {"name": "Government"}},
                          {"name": "Ye Guangfu", "agency": {"abbrev": "CMSA"}, "type": {"name": "Government"}},
                          {"name": "Fedor", "agency": {"abbrev": "RFSA"}, "type": {"name": "Non-Human"}}]}


def _ll2(url):
    import json
    if "/launches/" in url:
        return json.dumps(LL2_LAUNCHES)
    if "/events/" in url:
        return json.dumps(LL2_EVENTS)
    if "/astronauts/" in url:
        return json.dumps(LL2_PEOPLE)
    raise AssertionError(url)


def _horizons(url):
    import json
    km = {"'-31'": 25.9e9, "'-32'": 21.6e9, "'-98'": 9.3e9, "'-159'": 600e6}
    for hid, d in km.items():
        if hid in url:
            au = d / 149_597_870.7
            return json.dumps({"result": f"header\n$$SOE\n 2026-Dec-10 00:00  {au:.9f}  1.2345678\n$$EOE\n"})
    raise OSError("not this one")


@pytest.mark.parametrize("kind", ["q_launches", "q_people", "q_live"])
def test_the_news_is_off_and_fetches_nothing(skill, kind, monkeypatch):
    from ovos_skill_space_teacher import spacenews
    monkeypatch.setattr(spacenews, "_get_json", lambda *a, **k: _no_network("anything"))
    a = skill.sky_answer("", kind)
    assert "slået fra" in a.said and "kontrolpanelet" in a.said


def test_launches_and_happenings(skill, tmp_path):
    skill.settings["space_news"] = True
    skill.iss_dir = lambda: str(tmp_path)
    skill.news_get = _ll2
    said = skill.sky_answer("hvornår er den næste raketopsendelse").said
    assert "Falcon 9" in said and "Kennedy Space Center" in said and "mennesker om bord" in said
    assert "Ariane 6" in said and "tidspunktet er ikke fastlagt" in said
    assert "Rumvandring fra ISS" in said and "Launch Library 2" in said


def test_who_is_in_space(skill, tmp_path):
    skill.settings["space_news"] = True
    skill.iss_dir = lambda: str(tmp_path)
    skill.news_get = _ll2
    said = skill.sky_answer("hvem er i rummet lige nu").said
    assert "2 mennesker" in said and "Andreas Mogensen" in said and "Tiangong" in said and "Fedor" not in said


def test_whats_live(skill, tmp_path):
    skill.settings["space_news"] = True
    skill.iss_dir = lambda: str(tmp_path)
    skill.news_get = _ll2
    said = skill.sky_answer("hvad sender nasa tv").said
    assert "Rumvandring fra ISS" in said and "NASA+" in said


def test_the_news_is_kept_for_hours(tmp_path):
    from ovos_skill_space_teacher import spacenews
    calls = []
    get = lambda url: (calls.append(url), _ll2(url))[1]      # noqa: E731
    assert spacenews.launches(str(tmp_path), NOW, get) and spacenews.launches(str(tmp_path), NOW, get)
    assert len(calls) == 1 and calls[0].startswith("https://ll.thespacedevs.com/")


def test_the_news_without_network(skill, tmp_path):
    skill.settings["space_news"] = True
    skill.iss_dir = lambda: str(tmp_path)
    skill.news_get = lambda url: (_ for _ in ()).throw(OSError("no network"))
    assert "kunne ikke hente" in skill.sky_answer("", "q_launches").said


def test_mars_is_worked_out_without_the_network(skill, monkeypatch):
    from ovos_skill_space_teacher import spacenews
    monkeypatch.setattr(spacenews, "_get_json", lambda *a, **k: _no_network("anything"))
    said = skill.sky_answer("hvor langt er der til mars").said
    assert "Mars er" in said and "millioner kilometer" in said and "Perseverance" in said


def test_the_probes_off_still_tells_about_mars(skill, monkeypatch):
    from ovos_skill_space_teacher import spacenews
    monkeypatch.setattr(spacenews, "_get_json", lambda *a, **k: _no_network("anything"))
    said = skill.sky_answer("hvor er rumsonderne").said
    assert "slået fra" in said and "Mars er" in said


def test_voyager_when_the_probes_are_on(skill, tmp_path):
    skill.settings["probes"] = True
    skill.iss_dir = lambda: str(tmp_path)
    skill.probes_get = _horizons
    said = skill.sky_answer("hvor er voyager 1").said
    assert "26 milliarder kilometer" in said and "1977" in said and "timer" in said
    assert "Voyager 2" not in said and "NASA/JPL" in said


def test_the_light_time_to_voyager():
    from ovos_skill_space_teacher import spacenews
    assert 23.5 < spacenews.light_time(25.9e9).total_seconds() / 3600 < 24.5


@pytest.mark.parametrize("lang", LANGS)
def test_the_news_and_probes_in_every_language(skill, lang, tmp_path):
    skill.state["lang"] = lang
    skill.iss_dir = lambda: str(tmp_path)
    skill.news_get, skill.probes_get = _ll2, _horizons
    for on in (False, True):
        skill.settings["space_news"] = skill.settings["probes"] = on
        for kind in ("q_events", "q_launches", "q_people", "q_live", "q_probes"):
            a = skill.sky_answer("", kind)
            assert a.lines, (lang, kind)
            for said, written in a.lines:
                assert said.strip() and written.strip() and "{" not in said and "}" not in written, (lang, kind, said)
