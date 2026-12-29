# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-space-teacher/main/icon.png' card_color='#1E2735' width='50' height='50' style='vertical-align:bottom'/> Space Teacher

> **Alpha, not reviewed yet** – none of the texts have been read through by an
> astronomer, a science teacher or an astronomy educator yet, and twelve of
> the fourteen languages are machine translated. It is out as an alpha, marked
> as not reviewed here, on PyPI, in the control panel and in the Emkay store:
> read [the guide](https://github.com/emkay-voice/ovos-skill-space-teacher/blob/main/docs/guide/README.md)
> first, and tell me if something is wrong. See [Review](#review).

The sky where you are, by voice. Ask what you can see in the sky tonight,
when the sun sets, what phase the Moon is in and when it is full moon, whether
you can see Jupiter, when there are shooting stars, or when the next eclipse
you can see from here is. Everything is worked out **on the device**, for its
place and the time now, with no network – so it works offline and on small
devices (Emkay Light). Made for [Emkay](https://github.com/emkay-voice/emkay),
works on any [OpenVoiceOS](https://openvoiceos.org).

It is built on [ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core),
the shared library behind Emkay's teachers. The everyday answers, the star
map, the lessons for all four levels, star signs, "Myth or fact?" and "go out
and find it" are here, with NASA pictures, the starry sky as a calm screen and –
if you turn them on – the International Space Station, rocket launches and
who is in space, and how far Voyager and the other probes are. What's coming
up in the sky is worked out offline. See [Milestones](#milestones).

| "What can I see in the sky tonight?" | "Show me the star map" |
|---|---|
| ![The sky tonight in Kvistgård](https://raw.githubusercontent.com/emkay-voice/ovos-skill-space-teacher/main/docs/screens/tonight.png) | ![The star map over Kvistgård](https://raw.githubusercontent.com/emkay-voice/ovos-skill-space-teacher/main/docs/screens/map.png) |
| **A lesson starts with a NASA picture** | **"Show me the starry sky" – the calm screen** |
| ![Earthrise before the lesson on spaceflight](https://raw.githubusercontent.com/emkay-voice/ovos-skill-space-teacher/main/docs/screens/picture.png) | ![The starry sky over Kvistgård, no words](https://raw.githubusercontent.com/emkay-voice/ovos-skill-space-teacher/main/docs/screens/calm.png) |

The screens are made by the teacher itself, for Kvistgård on 10 December 2026
in the evening. Earthrise: NASA.

[![Build](https://github.com/emkay-voice/ovos-skill-space-teacher/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-skill-space-teacher/actions/workflows/publish.yml)

## Examples

- "What can I see in the sky tonight?" – when it gets dark, the Moon, the planets you can see with your own eyes (when, which direction, how high), and shooting stars
- "When does the sun set?", "When does the sun rise tomorrow?", "How long is the day?"
- "What phase is the Moon in?", "When is the next full moon?", "When is it new moon?"
- "Which planets can I see tonight?", "Can I see Jupiter tonight?"
- "When are there shooting stars?", "When are the Perseids?"
- "When is the next eclipse?", "When is the next solar eclipse?"
- "What is a solar eclipse?", "Why is there an eclipse of the Moon?" – explained in a few sentences, with a drawing that moves
- "What's my star sign?", "Where is the Sun among the stars?"
- "What can I find in the sky tonight?"
- "What's happening in the sky?" – the next month's oppositions, planets close together, the Moon next to a planet, supermoons, equinoxes and solstices, eclipses and shooting stars, worked out on the device
- "How far is it to Mars?" – worked out on the device, with how long the rovers' radio signals take
- "When is the next rocket launch?", "Who is in space right now?", "What's on NASA TV?", "Where is Voyager 1?" – only when turned on (see [News from space](#news-from-space))
- "Show me the star map", "Which constellations can I see?" – the whole sky over you right now, or tonight when it's dark
- "Hvad kan jeg se på himlen i aften?", "Hvornår går solen ned?", "Hvornår er det fuldmåne?"

The questions are answered both as intents and in OVOS' common query, where the
teacher answers before Wikipedia: it knows the sky here and now, which an
encyclopedia can't. Every answer is written on the screen as it is said, with
the Moon drawn in its phase. After "what's in the sky tonight?" and the
planets it offers the **star map**: the whole sky with the stars to magnitude
5, our own constellation figures, the planets and the Moon – held over your
head with the top to the north, it matches the sky.

## Lessons

"Teach me about space" starts a lesson for the learner, at their level, like
the other teachers: a short talk and two small questions with choices, and it
remembers what you have been through ("what have I learned about space?").

- **Level 1** (the youngest): day and night, the Moon's phases, the planets in
  order, the stars are suns – and the game **"How big? How far?"**: how many
  Earths fit in the Sun, how long it takes to walk to the Moon, how long the
  Sun's light takes to reach us.
- **Level 2** (the older children): the solar system, the seasons, eclipses,
  shooting stars, the constellations, spaceflight – how old you'd be on Mars
  – and the game **"Which planet?"**: a clue, three planets, guess which.
- **Level 3** (13 and up): the lives of the stars, galaxies and light years,
  black holes and the Event Horizon Telescope, the Big Bang, exoplanets, and
  star signs.
- **Level 4** (grown-ups and the curious): finding your way in the sky with
  your hand and binoculars, how the teacher works out the sky, light
  pollution and dark skies.
- **"Myth or fact?"** from level 2: "the Moon has a dark side", "you can see
  the Great Wall from the Moon", "your star sign decides who you are" …

Every number in "How big? How far?" is worked out from the sizes and
distances, not typed in, and a test checks every lesson text in every
language.

- "Teach me about space", "Teach me about the planets", "Let's play which planet"
- "Teach me about black holes", "Let's play myth or fact"
- "Lær mig om rummet", "Lær mig om månens faser", "Lad os spille hvor stort og hvor langt", "Lær mig om sorte huller"

## Star signs

"What's my star sign?" or "where is the Sun among the stars?" says which
constellation the Sun really stands in today, and the calendar's sign – they
have drifted almost a whole sign apart because the Earth's axis wobbles
(precession), and the Sun also passes through Ophiuchus. Astrology is
explained kindly but clearly: an old tradition many enjoy, not science. This
one needs no place – the Sun is in the same spot among the stars seen from
everywhere.

## The International Space Station

"When can I see the space station?" tells you the next time it flies over
where you can see it – high enough, lit by the Sun, while your sky is dark –
where it comes up, how high it goes, where it disappears, and that it looks
like a bright star moving steadily without blinking.

It needs the network, so it is **off** until it is turned on in the control
panel. Then it fetches the station's orbit from
[CelesTrak](https://celestrak.org) at most once a day and keeps it on the
device; nothing about the device or the place is sent, and the request shows
in Emkay's network log like any other. Without the network it says so. The
passes are worked out on the device with SGP4 ([sgp4](https://pypi.org/project/sgp4/), MIT).

## What's happening in the sky

"What's happening in the sky?" lists the next 31 days: when an outer planet
is opposite the Sun (up all night and at its brightest), when Mercury or
Venus is farthest from the Sun, planets less than 2.5° apart, the Moon
next to a bright planet, a full moon that is a supermoon, the equinoxes and
solstices (longest or shortest day by the hemisphere), the eclipses you can
see from here and the peaks of the shooting stars. All of it is worked out on
the device with Astronomy Engine ([events.py](events.py)) – no network.

## News from space

Three more things need the network, and each is **off** until it is turned on
in the control panel, on its own:

- **Launches, landings and who is in space** – rocket launches (with the
  rocket, the place and the mission, and whether there are people on board),
  spacewalks, dockings and landings, who is on the ISS and on Tiangong, and
  what's streamed live (NASA+ and the agencies' channels). From
  [Launch Library 2](https://thespacedevs.com/llapi) by The Space Devs (free and
  open), kept on the device for 3 to 12 hours, because without a key it allows
  15 requests an hour.
- **The probes out there** – how far Voyager 1 and 2, New Horizons, Europa
  Clipper, Juice, Psyche, the Parker Solar Probe and the James Webb telescope
  are, and how long their radio signals take, with a sentence about each.
  From NASA/JPL's [Horizons](https://ssd.jpl.nasa.gov/horizons/), fetched at
  most once a day. Mars is always worked out on the device.
- **The International Space Station** (below).

Only facts, times, names and numbers are used – no texts or pictures from
these services. Nothing about the device or the place is sent, every request
shows in Emkay's network log, and without the network the teacher says so
(or uses what it fetched last).

## The starry sky as a calm screen

"Show me the starry sky" fills the screen with the sky over you right now –
only the stars, the Moon and the planets, no words – and turns it with the
real sky every five minutes, for up to three hours or until you say stop. It
is part of the Space Teacher, because it is the star map without its labels.

## Go out and find it

"What can I find in the sky tonight?" picks up to three things that are up
when it's dark – the Moon, the brightest planet, an easy constellation – tells
you where to look, asks if you found it, and gives a hint if you didn't.

## The place

The place is `location` in `mycroft.conf` (Location in the settings) – its
latitude, longitude and time zone. With no location, or with OpenVoiceOS'
default (Lawrence, Kansas, which nobody chose), the teacher says it doesn't
know where you are and how to set it, instead of answering for the wrong sky.
Nothing about where you live or look is kept.

## How it works out the sky

- The Sun, the Moon and the planets: [Astronomy Engine](https://github.com/cosinekitty/astronomy)
  by Don Cross (MIT), pure Python – about an arcminute's accuracy, and all of
  "tonight" in about a tenth of a second ([sky.py](sky.py)).
- Dark enough for the planets: the Sun 6° below the horizon. A planet counts
  as visible from 7° up (Mercury and Venus from 4°). Eight compass directions;
  "low", "halfway up", "high up".
- Shooting stars: the usual peaks from the International Meteor
  Organization's calendar, said as "the night of …", with how bright the Moon
  is that night.
- Eclipses: only those that can be seen from the place – a partial or total
  eclipse of the Moon with the Moon up, an eclipse of the Sun covering at
  least 5% of it with the Sun up. Every answer about an eclipse of the Sun
  ends with never looking straight at the Sun.
- It can't see the clouds, and says so.

## Data and licences

Apache-2.0, and everything it uses fits with that. The bright stars on the
star map are the Yale Bright Star Catalogue's (5th revised edition, via NASA
HEASARC, a US government work): [stars.json](stars.json), made by
[tools/make_stars.py](tools/make_stars.py). The constellation figures are our
own, drawn between stars by their Bayer names ([constellations.py](constellations.py)). HYG and OpenNGC are CC BY-SA 4.0 and will
only ever be in a separate data package with its own licence and credit –
never in this repository; a test checks it. Four NASA and NASA/JPL pictures
(the Earth from Apollo 17, Earthrise, the Pale Blue Dot, the Earth and Mars)
are in [pictures/](pictures/CREDITS.md), made small by `tools/get_pictures.py`
and credited on the screen; no logos, no pictures of people, nothing by a
third party. The International Space Station is
optional and off to begin with: its orbit (public data from CelesTrak) is
fetched only when it is turned on, and the request shows in the network log. The same goes for
the news from space (Launch Library 2 by The Space Devs) and the probes (NASA/JPL Horizons): off to
begin with, facts and numbers only. Star signs are explained astronomically, and astrology
kindly but clearly as a tradition, not science. Details in
[the guide](docs/guide/en/02-data-and-licences.md).

## Review

Every text is in [review.json](review.json), marked as not reviewed. A text
counts as reviewed when it has a reviewer – an astronomer, a science teacher
or an astronomy educator – and a date. Until every text in every language is
reviewed, only alphas (`vX.Y.ZaN`) are released: the workflow's `reviewed` job
stops anything else, and the README, PyPI, the control panel and the Emkay
store say it isn't reviewed.

`python tools/review.py --left` shows what's left, and
`python tools/transcript.py da-DK "hvad kan jeg se på himlen i aften" --place kvistgaard --at 2026-12-10T20:45`
prints an answer as it is said and written, for a place and a time.

## A guide

[docs/guide](docs/guide/README.md), in Danish and English, also as PDFs: what
the teacher is and isn't, how it works out the sky, the data and licences,
how to review – and every answer, worked out by the teacher itself for
Kvistgård, Tromsø and a device with no location, the screens, and a review
sheet with one line per text. Most of it is made by `tools/make_guide.py`
(`--pdf` needs `pip install markdown weasyprint`).

## Milestones

1. ~~"What's in the sky tonight?" and the everyday answers~~ – done
2. ~~The star map with the bright stars and the constellations~~ – done
3. ~~Levels 1 and 2 with "How big? How far?" and "Which planet?"~~ – done
4. ~~Levels 3 and 4, star signs, "Myth or fact?", "go out and find it", NASA pictures,
   the starry sky as a calm screen~~ – done
5. ~~The International Space Station (optional, network)~~ – done
6. ~~What's happening in the sky, launches and landings, who is in space, live from space and the
   probes out there (optional, network)~~ – this release

## Settings

In the control panel: whether it answers questions asked of the whole
assistant, whether it writes on the screen, and whether it may fetch the
space station's orbit, the news from space and the probes' distances – each on its own, all off to
begin with.

## Without the control panel

The settings are in `~/.config/mycroft/skills/ovos-skill-space-teacher.emkay-voice/settings.json`:

| Setting | Default | What it does |
|---|---|---|
| `practice_count` | `6` | Questions or problems per lesson, 3–20 |
| `explain` | `"normal"` | `"normal"`: a level the learner already knows starts with one done together. `"short"`: straight to practice |
| `answer_seconds` | `60` | How long the teacher waits for an answer before asking again, 20–300 seconds |
| `answer_questions` | `true` | Answer questions about the subject when they're asked of the assistant, before Wikipedia and others, and offer to show more |
| `show_board` | `true` | Write on the screen while the teacher talks |
| `demo_pause` | `2` | "Show me all the examples": the pause between them, in seconds |
| `iss` | `false` | The space station's passes: fetches its orbit from [CelesTrak](https://celestrak.org) once a day |
| `space_news` | `false` | Launches, landings and who is in space: fetched from [Launch Library 2](https://thespacedevs.com) |
| `probes` | `false` | How far Voyager and the other probes are: fetched from NASA/JPL's [Horizons](https://ssd.jpl.nasa.gov/horizons/) once a day |
| `learners_file` | not set | Another file for the learners and their progress than the one all the teachers share |

For example, to let it find when the space station passes:

```json
{
  "iss": true
}
```

OpenVoiceOS makes the file the first time the skill runs: add your line inside its `{ }` and keep
the rest. Changes work from the next lesson; restart OpenVoiceOS after changing `learners_file`.

Nothing about the device or the place is sent to any of the three.

## Languages

All 14 Emkay languages: ca-ES, da-DK, de-DE, en-US, es-ES, eu-ES, fr-FR,
gl-ES, it-IT, nb-NO, nl-NL, pt-BR, pt-PT and sv-SE. Danish and English are
written by hand; the other twelve are machine translated
([tools/translations](tools/translations)) and, like everything else here,
not reviewed. Corrections go through OVOS Localize like every other skill.

## Category
**Education**

## Tags
#education #teacher #astronomy #space #sky #family

## Questions and ideas

Ask, share an idea or show what you made in [Teachers](https://github.com/orgs/emkay-voice/discussions/categories/teachers) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-space-teacher/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
