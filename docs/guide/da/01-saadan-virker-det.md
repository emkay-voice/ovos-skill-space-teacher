# Sådan virker det

## Stedet og tiden

Stedet er placeringen i `mycroft.conf`, altså Placering i Emkays indstillinger
eller i kontrolpanelet. Læreren bruger bredde- og længdegraden og tidszonen.
Tiden er enhedens ur.

Har enheden ingen placering, eller har den OpenVoiceOS' standardplacering
(Lawrence i Kansas, som ingen har valgt), svarer læreren ikke for et forkert
sted. Den siger:

> Jeg ved ikke, hvor du er, så jeg kan ikke regne din himmel ud – himlen ser
> forskellig ud fra hvert sted på Jorden. Sæt din by i kontrolpanelet under
> Placering, så kan jeg fortælle dig det.

Læreren gemmer intet om, hvor du bor eller kigger. Den gemmer kun, hvilke
emner en profil har været igennem, og det bliver først relevant, når
lektionerne kommer.

## Regnestykket

Solen, Månen og planeterne regnes ud med **Astronomy Engine** af Don Cross
(MIT-licens). Den er skrevet i ren Python, så den kører i browseren i Emkay og
på små enheder (Emkay Light). Den er nøjagtig til omkring et bueminut, hvilket
er langt bedre, end øjet kan se. Hele "hvad kan jeg se på himlen i aften?"
tager omkring en tiendedel sekund.

- **Mørkt nok til planeterne** regnes fra, når Solen er 6° under horisonten
  (borgerligt tusmørke). Så kan man se de klare planeter og stjerner.
- **En planet kan ses**, når den står mindst 7° over horisonten. Merkur og
  Venus regnes fra 4°, fordi de altid står lavt i tusmørket. Lavere end det
  skjuler huse og træer dem.
- **Retningen** siges med otte verdenshjørner, og **højden** som "lavt"
  (under 15°), "halvt oppe" (15–40°) eller "højt oppe".
- **Tider** for planeterne afrundes til fem minutter og siges "omkring". Solop-
  og solnedgang siges på minuttet.
- **Månens fase** er et navn (nymåne, tiltagende segl, første kvarter …) og
  den procentdel, der er lyst op. Skærmen tegner Månen, som den ser ud fra den
  nordlige halvkugle. Syd for ækvator bliver tegningen spejlet.
- **Stjerneskud:** sværmenes datoer er de sædvanlige toppe fra
  International Meteor Organization. De flytter sig omkring en dag fra år til
  år, og derfor siges de som "natten til …". Antallet er det højeste, man kan
  se under en helt mørk himmel. I praksis ser man færre.
- **Formørkelser:** kun dem, man kan se herfra. Ved en måneformørkelse skal
  Månen være oppe på det tidspunkt, hvor formørkelsen er størst, og de svage
  halvskyggeformørkelser er sorteret fra. En solformørkelse skal dække mindst
  5 % af Solen. Læreren kigger 6 år frem efter måneformørkelser og 12 år frem
  efter solformørkelser.

## Sikkerhed

Hvert svar om en solformørkelse slutter med:

> Kig aldrig direkte på Solen – heller ikke med solbriller. Brug rigtige
> solformørkelsesbriller, eller lav en hulkamera af en papkasse.

## Sprog

Dansk og engelsk er skrevet i hånden. De andre 12 sprog er maskinoversat fra
engelsk og er ikke gennemset, ligesom alt andet her. Rettelser går gennem
OVOS Localize ligesom ved alle andre skills.
