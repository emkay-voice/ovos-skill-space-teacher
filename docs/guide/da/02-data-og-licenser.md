# Data og licenser

Rumlæreren er Apache-2.0. Alt, den bruger, skal kunne stå sammen med det.

| Hvad | Kilde | Licens | Hvor |
|---|---|---|---|
| Sol, måne, planeter, faser, formørkelser | Astronomy Engine (Don Cross) | MIT | En afhængighed (`astronomy-engine` på PyPI) |
| Stjerneskudssværmenes datoer | International Meteor Organization, Meteor Shower Calendar | Fakta, skrevet ind selv | `sky.py` |
| De klare stjerner (milepæl 2) | Yale Bright Star Catalog via NASA HEASARC | Amerikansk statsværk | En lille datafil |
| Flere stjerner, navne og afstande (senere) | HYG-databasen | CC BY-SA 4.0 | **Kun** i en separat datapakke med sin egen licens og kredit |
| Galakser, tåger og stjernehobe (senere) | OpenNGC | CC BY-SA 4.0 | **Kun** i en separat datapakke med sin egen licens og kredit |
| Stjernebillede-linjer (milepæl 2) | Tegnes selv efter de 88 IAU-stjernebilleder | – | Licensen tjekkes først, før andres linjer (fx Stellarium) bruges |
| Billeder (milepæl 4) | NASA og JPL | Krediteres | Logoer og tredjepartsbilleder bruges ikke |
| Den Internationale Rumstation (milepæl 5) | Baneelementer fra internettet | – | Valgfri. Kræver netværk, vises i netværksloggen og kan slås fra |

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
