"""What's happening in space – the parts that come from the internet, each
off until it is turned on in the control panel:

* rocket launches, landings, dockings, spacewalks and flybys, and who is in
  space right now, from Launch Library 2 by The Space Devs
  (https://thespacedevs.com/llapi – free and open; 15 requests an hour
  without a key, so everything is kept for hours);
* how far the probes out there are, from NASA/JPL's Horizons
  (https://ssd.jpl.nasa.gov/horizons/), fetched at most once a day.

Nothing about the device or the place is sent. The requests show in Emkay's
network log like any other. Only facts, times, names and numbers are used –
no texts or pictures from these services.
"""
import datetime as dt
import json
import re
import time
from dataclasses import dataclass
from os.path import getmtime, isfile, join
from typing import List, Optional

LL2 = "https://ll.thespacedevs.com/2.3.0"
HORIZONS = ("https://ssd.jpl.nasa.gov/api/horizons.api?format=json&COMMAND='{id}'&OBJ_DATA='NO'"
            "&MAKE_EPHEM='YES'&EPHEM_TYPE='OBSERVER'&CENTER='500@399'&START_TIME='{start}'"
            "&STOP_TIME='{stop}'&STEP_SIZE='1%20d'&QUANTITIES='20'")
#: how long a fetched answer is kept (seconds)
KEEP = {"launches": 3 * 3600, "events": 3 * 3600, "people": 12 * 3600, "probes": 24 * 3600}
#: the probes, by their Horizons id
PROBES = {"voyager_1": "-31", "voyager_2": "-32", "new_horizons": "-98", "europa_clipper": "-159",
          "juice": "-28", "psyche": "-255", "parker": "-96", "jwst": "-170"}
KM_PER_AU = 149_597_870.7
LIGHT_KM_S = 299_792.458
#: Launch Library's agencies on the Chinese station; everyone else in space is on the ISS
TIANGONG = {"CNSA", "CMSA"}


@dataclass
class Launch:
    when: dt.datetime
    exact: bool                  # the time is known to the minute or hour
    rocket: str
    mission: str
    place: str
    crewed: bool
    live: bool


@dataclass
class Happening:
    when: dt.datetime
    exact: bool
    name: str
    kind: str                    # Launch Library's event type, e.g. "Spacewalk", "Docking", "Flyby"
    video: bool


@dataclass
class Person:
    name: str
    agency: str

    @property
    def station(self) -> str:
        return "tiangong" if self.agency in TIANGONG else "iss"


def _get_json(url: str, get=None):
    if get is not None:
        return json.loads(get(url))
    import requests
    r = requests.get(url, timeout=15, headers={"Accept": "application/json"})
    r.raise_for_status()
    return r.json()


def cached(cache_dir: str, name: str, url: str, get=None):
    """A service's answer, kept for KEEP[name]; an older copy when the network
    fails; None when there is none."""
    path = join(cache_dir, f"space_{name}.json")
    fresh = isfile(path) and time.time() - getmtime(path) < KEEP[name]
    if not fresh:
        try:
            data = _get_json(url, get)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            return data
        except Exception:  # noqa: BLE001 – no network: an older answer is still better than none
            pass
    if isfile(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return None


def _when(s: Optional[str]) -> Optional[dt.datetime]:
    if not s:
        return None
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def _exact(precision) -> bool:
    return ((precision or {}).get("abbrev") or "").upper() in ("SEC", "MIN", "HR", "H")


def launches(cache_dir: str, now: dt.datetime, get=None, n: int = 3) -> Optional[List[Launch]]:
    data = cached(cache_dir, "launches", f"{LL2}/launches/upcoming/?limit=15&mode=normal&hide_recent_previous=true",
                  get)
    if data is None:
        return None
    out = []
    for r in data.get("results", []):
        when = _when(r.get("net"))
        if not when or when < now - dt.timedelta(hours=1):
            continue
        rocket = (((r.get("rocket") or {}).get("configuration") or {}).get("name")
                  or r.get("name", "").split("|")[0].strip())
        mission = (r.get("mission") or {}).get("name") or r.get("name", "").split("|")[-1].strip()
        place = ((r.get("pad") or {}).get("location") or {}).get("name") or ""
        mtype = ((r.get("mission") or {}).get("type") or "").lower()
        crewed = "human" in mtype or "crew" in (r.get("name") or "").lower()
        out.append(Launch(when, _exact(r.get("net_precision")), rocket, mission, place.split(",")[0], crewed,
                          bool(r.get("webcast_live"))))
    out.sort(key=lambda x: x.when)
    return out[:n]


def happenings(cache_dir: str, now: dt.datetime, get=None, n: int = 3) -> Optional[List[Happening]]:
    data = cached(cache_dir, "events", f"{LL2}/events/upcoming/?limit=15", get)
    if data is None:
        return None
    out = []
    for r in data.get("results", []):
        when = _when(r.get("date"))
        if not when or when < now - dt.timedelta(hours=1):
            continue
        out.append(Happening(when, _exact(r.get("date_precision")), r.get("name") or "",
                             (r.get("type") or {}).get("name") or "", bool(r.get("vid_urls"))))
    out.sort(key=lambda x: x.when)
    return out[:n]


def people(cache_dir: str, get=None) -> Optional[List[Person]]:
    data = cached(cache_dir, "people", f"{LL2}/astronauts/?in_space=true&limit=50&mode=list", get)
    if data is None:
        return None
    return [Person(r.get("name") or "", ((r.get("agency") or {}).get("abbrev") or ""))
            for r in data.get("results", []) if ((r.get("type") or {}).get("name") or "") != "Non-Human"]


def probes(cache_dir: str, now: dt.datetime, get=None) -> Optional[dict]:
    """probe id -> distance from Earth in km, worked out by Horizons for today."""
    path = join(cache_dir, "space_probes.json")
    if isfile(path) and time.time() - getmtime(path) < KEEP["probes"]:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    day = now.astimezone(dt.timezone.utc).date()
    out = {}
    for pid, hid in PROBES.items():
        try:
            res = _get_json(HORIZONS.format(id=hid, start=day, stop=day + dt.timedelta(days=1)), get)["result"]
            row = res.split("$$SOE", 1)[1].split("$$EOE", 1)[0].strip().splitlines()[0]
            au = float(re.findall(r"[-+]?\d+\.\d+", row)[-2])
            out[pid] = au * KM_PER_AU
        except Exception:  # noqa: BLE001 – one probe missing doesn't stop the others
            continue
    if out:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f)
        return out
    if isfile(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return None


def light_time(km: float) -> dt.timedelta:
    return dt.timedelta(seconds=km / LIGHT_KM_S)
