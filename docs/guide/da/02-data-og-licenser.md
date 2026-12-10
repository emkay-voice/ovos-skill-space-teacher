# Data og licenser

Rumlæreren er Apache-2.0. Alt, den bruger, skal kunne stå sammen med det.

| Hvad | Kilde | Licens | Hvor |
|---|---|---|---|
| Sol, måne, planeter, faser, formørkelser | Astronomy Engine (Don Cross) | MIT | En afhængighed (`astronomy-engine` på PyPI) |
| Stjerneskudssværmenes datoer | International Meteor Organization, Meteor Shower Calendar | Fakta, skrevet ind selv | `sky.py` |
| De klare stjerner (milepæl 2) ✅ | Yale Bright Star Catalogue, 5. udgave, via NASA HEASARC | Amerikansk statsværk | `stars.json`: 2.887 stjerner til størrelse 5,5, lavet med `tools/make_stars.py` |
| Flere stjerner, navne og afstande (senere) | HYG-databasen | CC BY-SA 4.0 | **Kun** i en separat datapakke med sin egen licens og kredit |
| Galakser, tåger og stjernehobe (senere) | OpenNGC | CC BY-SA 4.0 | **Kun** i en separat datapakke med sin egen licens og kredit |
| Stjernebillede-linjer (milepæl 2) ✅ | Tegnet selv mellem stjernerne ud fra deres Bayer-navne – 30 kendte figurer, alle dyrekredsens 12 | – | `constellations.py`. Hvilket stjernebillede et punkt ligger i, kommer fra IAU-grænserne i Astronomy Engine |
| Billeder (milepæl 4) ✅ | NASA og NASA/JPL-Caltech: Jorden fra Apollo 17, Earthrise, Pale Blue Dot, Jorden og Mars | Ikke ophavsretligt beskyttet til undervisning; krediteres | `pictures/`, gjort små med `tools/get_pictures.py`; krediteret på skærmen og i `pictures/CREDITS.md`. Ingen logoer, ingen billeder af personer, intet fra tredjeparter |
| Den Internationale Rumstation (milepæl 5) ✅ | Banen (TLE) fra CelesTrak, regnet med SGP4 (`sgp4`, MIT) | Offentlige data | Slået fra, til den slås til i kontrolpanelet. Hentes højst én gang om dagen og gemmes på enheden; der sendes intet om enheden eller stedet; hentningen ses i netværksloggen |
| Det sker på himlen (milepæl 6) ✅ | Regnet med Astronomy Engine | MIT | `events.py`, uden netværk |
| Opsendelser, landinger, hvem der er i rummet, live (milepæl 6) ✅ | Launch Library 2 af The Space Devs | Fri og åben API; der bruges kun fakta, tider, navne og tal | Slået fra, til den slås til. Gemmes på enheden i 3–12 timer; der sendes intet om enheden eller stedet; hentningerne ses i netværksloggen |
| Hvor langt væk sonderne er (milepæl 6) ✅ | NASA/JPL Horizons | Amerikansk statsligt værk | Slået fra, til den slås til. Hentes højst én gang om dagen; Mars regnes ud på enheden |

CC BY-SA-data må aldrig ligge i Apache-koden. En test i repoet
(`test_no_share_alike_data_in_the_package`) sikrer, at der ikke kommer nogen
filer fra HYG, OpenNGC eller Stellarium ind i pakken.

## Stjernetegn og astrologi (milepæl 4)

- **Astronomisk:** Dyrekredsens stjernebilleder er dem, Solen ser ud til at
  gå igennem i løbet af året. Læreren viser, hvor Solen står i dag, og at "dit"
  stjernetegn ikke længere passer med stjernebilledet, fordi Jorden langsomt
  vipper (præcession).
- **Astrologi** forklares venligt og uden hån som en gammel tradition og tro,
  som mange kender fra horoskoper. Læreren siger klart, at det ikke er
  videnskab, og at stjernerne ikke bestemmer, hvordan man er.
