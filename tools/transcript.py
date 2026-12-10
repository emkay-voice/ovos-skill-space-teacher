"""What the Space Teacher says, and what it shows, for a question at a place and a time.

    python tools/transcript.py da-DK "hvad kan jeg se på himlen i aften"
    python tools/transcript.py en-US "when is the next eclipse" --place kvistgaard --at 2026-12-10T20:45
    python tools/transcript.py da-DK "hvornår går solen ned" --place none      # no location set
    python tools/transcript.py da-DK "hvad kan jeg se på himlen i aften" --svg tonight.svg

The places are in PLACES; "none" is a device nobody has set a location on.
"""
import argparse
import datetime as dt
import sys
from zoneinfo import ZoneInfo

from ovos_utils.fakebus import FakeBus

from ovos_skill_space_teacher import SpaceTeacherSkill, board

PLACES = {
    "kvistgaard": ("Kvistgård", 56.0015, 12.4986, "Europe/Copenhagen", "DK", "84"),
    "copenhagen": ("København", 55.6761, 12.5683, "Europe/Copenhagen", "DK", "84"),
    "tromso": ("Tromsø", 69.6492, 18.9553, "Europe/Oslo", "NO", "55"),
    "london": ("London", 51.5072, -0.1276, "Europe/London", "GB", "ENG"),
    "sydney": ("Sydney", -33.8688, 151.2093, "Australia/Sydney", "AU", "NSW"),
}


def location(key: str) -> dict:
    if key == "none":
        return {}
    name, lat, lon, tz, country, region = PLACES[key]
    return {"city": {"name": name, "state": {"code": region, "country": {"code": country}}},
            "coordinate": {"latitude": lat, "longitude": lon}, "timezone": {"code": tz}}


def make(lang: str, place: str, at: dt.datetime) -> SpaceTeacherSkill:
    SpaceTeacherSkill.__del__ = lambda self: None
    SpaceTeacherSkill.lang = property(lambda self: lang)
    loc = location(place)
    SpaceTeacherSkill.location = property(lambda self: loc)
    s = SpaceTeacherSkill(bus=FakeBus(), skill_id="ovos-skill-space-teacher.transcript")
    s.initialize()
    s.clock = at
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lang")
    ap.add_argument("question")
    ap.add_argument("--place", default="kvistgaard", help=", ".join(list(PLACES) + ["none"]))
    ap.add_argument("--at", help="local time, e.g. 2026-12-10T20:45 (default: now)")
    ap.add_argument("--svg", help="write the screen at the end of the answer to this file")
    a = ap.parse_args()
    tz = ZoneInfo(PLACES[a.place][3]) if a.place in PLACES else dt.timezone.utc
    at = dt.datetime.fromisoformat(a.at).replace(tzinfo=tz) if a.at else dt.datetime.now(tz)
    s = make(a.lang, a.place, at)
    answer = s.sky_answer(a.question)
    if answer is None:
        sys.exit("not a question about the sky")
    print(f"# {answer.title}" + (f" · {answer.place}" if answer.place else ""))
    for said, written in answer.lines:
        print(f"  said:    {said}")
        if written != said:
            print(f"  written: {written}")
    if a.svg:
        with open(a.svg, "w", encoding="utf-8") as f:
            f.write(board.svg(answer.board()))
    s.shutdown()


if __name__ == "__main__":
    main()
