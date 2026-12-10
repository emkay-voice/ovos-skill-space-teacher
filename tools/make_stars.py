"""Make data/stars.json – the stars for the star map – from the Yale Bright Star
Catalogue, 5th revised edition (Hoffleit & Warren 1991), as NASA's HEASARC
serves it (table bsc5p, a US government work):

    curl -O https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_bsc5p.tdat.gz
    python tools/make_stars.py heasarc_bsc5p.tdat.gz

Only what the map needs is kept, for the stars down to magnitude MAX_MAG:
[HR number, right ascension and declination (J2000, degrees), magnitude,
Bayer name ("Alp UMa") or ""]. The Bayer names are what the constellation
lines in constellations.py are drawn between.
"""
import gzip
import json
import re
import sys
from os.path import dirname, join

ROOT = dirname(dirname(__file__))
MAX_MAG = 5.5
#: "50Alp UMa", "77The1Tau", "Mu 1Sco" -> "Alp UMa", "The Tau", "Mu Sco"
BAYER = re.compile(r"^\d*([A-Z][a-z]{1,2})\s?(\d?)\s*([A-Z][A-Za-z]{2})$")


def rows(path):
    with gzip.open(path, "rt", encoding="latin-1") as f:
        fields, data = None, False
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("line[1] = "):
                fields = line.split("=", 1)[1].split()
            elif line.startswith("<DATA>"):
                data = True
            elif line.startswith("<END>"):
                break
            elif data and line:
                yield dict(zip(fields, line.split("|")))


def main(path):
    stars, best = [], {}
    for r in rows(path):
        try:
            mag, ra, dec, hr = float(r["vmag"]), float(r["ra"]), float(r["dec"]), int(r["hr"])
        except (ValueError, KeyError):
            continue
        if mag > MAX_MAG:
            continue
        bayer = ""
        m = BAYER.match((r.get("alt_name") or "").strip())
        if m:
            bayer = f"{m.group(1)} {m.group(3)}"
            # Zet1 Sco and Zet2 Sco: the brighter one carries the name
            if bayer in best and best[bayer][3] <= mag:
                bayer = ""
            else:
                if bayer in best:
                    best[bayer][4] = ""
        star = [hr, round(ra, 3), round(dec, 3), round(mag, 2), bayer]
        if bayer:
            best[bayer] = star
        stars.append(star)
    stars.sort(key=lambda s: s[3])
    out = {"_source": "Yale Bright Star Catalogue, 5th revised ed. (Hoffleit & Warren 1991), via NASA HEASARC "
                      "(heasarc_bsc5p). A US government work. Kept: HR, RA and Dec J2000 (degrees), V magnitude, "
                      f"Bayer name; stars to magnitude {MAX_MAG}.",
           "stars": stars}
    with open(join(ROOT, "stars.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, separators=(",", ":"))
    print(f"{len(stars)} stars, {sum(1 for s in stars if s[4])} with a Bayer name")


if __name__ == "__main__":
    main(sys.argv[1])
