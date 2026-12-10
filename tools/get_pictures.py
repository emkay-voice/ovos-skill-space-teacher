"""Fetch the few NASA and NASA/JPL pictures the lessons show, make them small
(about 640 px wide, JPEG) and write pictures/CREDITS.md.

Only pictures by NASA or NASA/JPL-Caltech: they aren't under copyright for
teaching, but they are credited, no NASA logos or insignia are shown, and
nothing by a third party (a university, an institute, a citizen scientist)
is used. Pictures of people are left out.

    python tools/get_pictures.py
"""
import io
import json
import urllib.request
from os.path import dirname, join

from PIL import Image

ROOT = dirname(dirname(__file__))
OUT = join(ROOT, "pictures")

#: picture id -> (NASA id, the credit to show, what it is)
PICTURES = {
    "blue_marble": ("as17-148-22727", "NASA", "The Earth seen by the Apollo 17 crew on the way to the Moon, 1972"),
    "earthrise": ("as08-14-2383", "NASA", "Earthrise: the Earth over the Moon's horizon, seen from Apollo 8, 1968"),
    "pale_blue_dot": ("PIA23645", "NASA/JPL-Caltech",
                      "Pale Blue Dot Revisited: the Earth as a dot seen by Voyager 1 from 6 billion kilometres"),
    "earth_mars": ("PIA02570", "NASA/JPL", "The Earth and Mars side by side, to scale"),
}


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=60) as f:
        return f.read()


def best(nasa_id: str) -> str:
    files = json.loads(fetch(f"https://images-assets.nasa.gov/image/{nasa_id}/collection.json"))
    for want in ("~medium.jpg", "~large.jpg", "~orig.jpg"):
        for f in files:
            if f.endswith(want):
                return f.replace("http://", "https://")
    raise SystemExit(f"no picture for {nasa_id}")


def main():
    lines = ["# Pictures", "",
             "Pictures by NASA and NASA/JPL-Caltech, from [NASA's image library](https://images.nasa.gov), made",
             "smaller by `tools/get_pictures.py`. NASA's pictures aren't under copyright for teaching and",
             "information; they are credited here and on the screen. No NASA logos or insignia are shown, and",
             "nothing by a third party is used. NASA doesn't endorse this teacher.", ""]
    for pid, (nasa_id, credit, what) in PICTURES.items():
        img = Image.open(io.BytesIO(fetch(best(nasa_id)))).convert("RGB")
        img.thumbnail((640, 640))
        img.save(join(OUT, f"{pid}.jpg"), "JPEG", quality=78, optimize=True, progressive=True)
        lines.append(f"- `{pid}.jpg` – {what}. Credit: {credit}. "
                     f"[{nasa_id}](https://images.nasa.gov/details/{nasa_id})")
        print(pid, img.size)
    with open(join(OUT, "CREDITS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
