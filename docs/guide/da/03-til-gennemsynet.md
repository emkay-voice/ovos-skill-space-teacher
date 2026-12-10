# Til gennemsynet

Teksterne skal læses igennem af en **astronom**, en **naturfagslærer** eller
en, der **formidler astronomi** (fx på et planetarium). Indtil hver tekst på
alle sprog har en gennemlæser, en rolle og en dato, er læreren en alpha.
README'en, PyPI, kontrolpanelet og Emkay-butikken skriver "Ikke gennemset
endnu", og workflowets `reviewed`-job stopper alle udgivelser, der ikke er en
alpha (`vX.Y.ZaN`).

## Hvad der skal tjekkes

- At svarene er **rigtige**: kig i kapitlet "Svarene", der er regnet ud af
  læreren selv for Kvistgård, Tromsø og en enhed uden placering, og sammenlign
  med en almanak eller et planetarieprogram.
- At **ordene** er til at forstå for et barn, og at de ikke siger mere, end
  regnestykket kan bære ("omkring klokken …", "hvis det er klart vejr").
- At **sikkerhedsteksten** om Solen er god nok.
- At de **maskinoversatte** sprog er til at forstå. En, der taler sproget,
  kan rette dem.

## Sådan bliver det skrevet ned

Hver tekst har en linje i `review.json`:

```json
"da-DK": {"meteors_what.dialog": {"reviewed": true, "by": "Navn", "role": "astronomer", "date": "2027-01-15"}}
```

Rollen er én af `astronomer`, `science_teacher` eller `astronomy_educator`.
`python tools/review.py --left` viser, hvad der mangler. Gennemsynsarket
(kapitel 11) har alle danske og engelske tekster på én linje hver, så det kan
printes og udfyldes.
