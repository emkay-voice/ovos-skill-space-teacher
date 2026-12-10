# Data and licences

The Space Teacher is Apache-2.0. Everything it uses has to fit with that.

| What | Source | Licence | Where |
|---|---|---|---|
| Sun, Moon, planets, phases, eclipses | Astronomy Engine (Don Cross) | MIT | A dependency (`astronomy-engine` on PyPI) |
| Shooting-star shower dates | International Meteor Organization, Meteor Shower Calendar | Facts, written in by hand | `sky.py` |
| The bright stars (milestone 2) | Yale Bright Star Catalog via NASA HEASARC | US government work | A small data file |
| More stars, names and distances (later) | The HYG database | CC BY-SA 4.0 | **Only** in a separate data package with its own licence and credit |
| Galaxies, nebulae and star clusters (later) | OpenNGC | CC BY-SA 4.0 | **Only** in a separate data package with its own licence and credit |
| Constellation lines (milestone 2) | Drawn by us from the 88 IAU constellations | – | The licence is checked before anyone else's lines (e.g. Stellarium's) are used |
| Pictures (milestone 4) | NASA and JPL | Credited | No logos and no third-party pictures |
| The International Space Station (milestone 5) | Orbital elements from the internet | – | Optional. Needs the network, shows in the network log and can be turned off |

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
