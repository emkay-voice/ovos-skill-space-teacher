# How it works

## The place and the time

The place is the location in `mycroft.conf`, that is Location in Emkay's
settings or in the control panel. The teacher uses its latitude, longitude
and time zone. The time is the device's clock.

When the device has no location, or has OpenVoiceOS' default location
(Lawrence, Kansas, which nobody chose), the teacher doesn't answer for the
wrong place. It says:

> I don't know where you are, so I can't work out your sky – the sky looks
> different from every place on Earth. Set your town in the control panel
> under Location, and then I can tell you.

The teacher keeps nothing about where you live or look. It only keeps which
lesson topics a profile has gone through, so the next lesson starts with a
new one.

## The arithmetic

The Sun, the Moon and the planets are worked out with **Astronomy Engine** by
Don Cross (MIT licence). It is pure Python, so it runs in the browser in Emkay
and on small devices (Emkay Light). It is accurate to about an arcminute,
which is far better than the eye can see. All of "what can I see in the sky
tonight?" takes about a tenth of a second.

- **Dark enough for the planets** counts from when the Sun is 6° below the
  horizon (civil twilight). Then the bright planets and stars show up.
- **A planet can be seen** when it is at least 7° above the horizon. Mercury
  and Venus count from 4°, because they always stand low in the twilight.
  Lower than that, houses and trees hide them.
- **The direction** is said as one of eight compass points, and **the
  height** as "low" (under 15°), "halfway up" (15–40°) or "high up".
- **Times** for the planets are rounded to five minutes and said with
  "about". Sunrise and sunset are said to the minute.
- **The Moon's phase** is a name (new moon, waxing crescent, first quarter …)
  and the percentage lit. The screen draws the Moon as it looks from the
  northern half of the Earth. South of the equator the drawing is mirrored.
- **Shooting stars:** the shower dates are the usual peaks from the
  International Meteor Organization. They move by about a day from year to
  year, so they are said as "the night of …". The number is the most you can
  see under a perfectly dark sky. In practice you see fewer.
- **Eclipses:** only the ones you can see from here. For an eclipse of the
  Moon, the Moon must be up when the eclipse is at its greatest, and the faint
  penumbral eclipses are left out. An eclipse of the Sun must cover at least
  5% of the Sun. The teacher looks 6 years ahead for eclipses of the Moon and
  12 years ahead for eclipses of the Sun.

## Safety

Every answer about an eclipse of the Sun ends with:

> Never look straight at the Sun – not even with sunglasses. Use real eclipse
> glasses, or make a pinhole viewer from a box.

## Languages

Danish and English are written by hand. The other 12 languages are machine
translated from English and, like everything else here, not reviewed.
Corrections go through OVOS Localize like for every other skill.
