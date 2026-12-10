# Data and licences

The Space Teacher is Apache-2.0. Everything it uses has to fit with that.

| What | Source | Licence | Where |
|---|---|---|---|
| Sun, Moon, planets, phases, eclipses | Astronomy Engine (Don Cross) | MIT | A dependency (`astronomy-engine` on PyPI) |
| Shooting-star shower dates | International Meteor Organization, Meteor Shower Calendar | Facts, written in by hand | `sky.py` |
| The bright stars (milestone 2) ✅ | Yale Bright Star Catalogue, 5th ed., via NASA HEASARC | US government work | `stars.json`: 2,887 stars to magnitude 5.5, made by `tools/make_stars.py` |
| More stars, names and distances (later) | The HYG database | CC BY-SA 4.0 | **Only** in a separate data package with its own licence and credit |
| Galaxies, nebulae and star clusters (later) | OpenNGC | CC BY-SA 4.0 | **Only** in a separate data package with its own licence and credit |
| Constellation lines (milestone 2) ✅ | Drawn by us between stars by their Bayer names – 30 well-known figures, all twelve of the zodiac | – | `constellations.py`. Which constellation a point is in comes from the IAU boundaries in Astronomy Engine |
| Pictures (milestone 4) ✅ | NASA and NASA/JPL-Caltech: the Earth from Apollo 17, Earthrise, the Pale Blue Dot, the Earth and Mars | Not under copyright for teaching; credited | `pictures/`, made small by `tools/get_pictures.py`; credited on the screen and in `pictures/CREDITS.md`. No logos, no pictures of people, nothing by a third party |
| The International Space Station (milestone 5) ✅ | The orbit (TLE) from CelesTrak, worked out with SGP4 (`sgp4`, MIT) | Public data | Off until turned on in the control panel. Fetched at most once a day and kept on the device; nothing about the device or place is sent; the request shows in the network log |
| What's happening in the sky (milestone 6) ✅ | Worked out with Astronomy Engine | MIT | `events.py`, offline |
| Launches, landings, who is in space, live (milestone 6) ✅ | Launch Library 2 by The Space Devs | Free and open API; only facts, times, names and numbers are used | Off until turned on. Kept on the device for 3–12 hours; nothing about the device or place is sent; the requests show in the network log |
| How far the probes are (milestone 6) ✅ | NASA/JPL Horizons | US government work | Off until turned on. Fetched at most once a day; Mars is worked out on the device |

CC BY-SA data must never be in the Apache code. A test in the repository
(`test_no_share_alike_data_in_the_package`) makes sure no HYG, OpenNGC or
Stellarium files find their way into the package.

## Star signs and astrology (milestone 4)

- **Astronomically:** the zodiac constellations are the ones the Sun seems to
  pass through during the year. The teacher shows where the Sun is today, and
  that "your" star sign no longer matches its constellation, because the
  Earth slowly wobbles (precession).
- **Astrology** is explained kindly and without mockery as an old tradition
  and belief that many people know from horoscopes. The teacher says clearly
  that it isn't science, and that the stars don't decide what you are like.
