"""Write the guide for parents, teachers and reviewers – docs/guide/ – from the
Space Teacher itself, in Danish and English.

    python tools/make_guide.py            # the Markdown and the screens
    python tools/make_guide.py --pdf      # and the PDFs (pip install markdown weasyprint)

The answers (chapter 10) are the teacher's own, worked out for fixed places
and times, so the guide says what the teacher really says; the screens are
drawn by board.py; the review sheet (chapter 11) is every text in locale/
with its state in review.json. The chapters told in words (00–03) are the
hand-written files in docs/guide/<da|en>/; this script leaves those alone.
"""
import argparse
import datetime as dt
import json
import os
import sys
from os.path import dirname, join
from zoneinfo import ZoneInfo

ROOT = dirname(dirname(os.path.abspath(__file__)))
GUIDE = join(ROOT, "docs", "guide")
sys.path.insert(0, join(ROOT, "tools"))

import transcript                       # noqa: E402
from ovos_skill_space_teacher import board   # noqa: E402
from ovos_teacher_core.speech import FullDate, time_value   # noqa: E402

LANGS = {"da": "da-DK", "en": "en-US"}
CPH = ZoneInfo("Europe/Copenhagen")

#: (place, local time, [questions]) – the places are tools/transcript.py's
SCENES = [
    ("kvistgaard", dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH),
     ["q_tonight", "q_sunset", "q_daylength", "q_moon_phase", "q_full_moon", "q_planets", "planet:jupiter",
      "planet:mercury", "planet:uranus", "q_meteors", "q_eclipse", "q_map", "q_sun_sign", "q_events", "q_probes"]),
    ("kvistgaard", dt.datetime(2027, 6, 21, 23, 0, tzinfo=CPH), ["q_tonight", "q_sunrise"]),
    ("tromso", dt.datetime(2026, 12, 21, 12, 0, tzinfo=ZoneInfo("Europe/Oslo")), ["q_sunrise"]),
    ("none", dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH), ["q_tonight"]),
]

WORDS = {
    "da": {
        "title": "Rumlæreren – en vejledning",
        "file": "rumlaereren-vejledning.pdf",
        "answers": "Svarene",
        "answers_intro": "Her er, hvad læreren svarer – regnet ud af læreren selv for faste steder og tidspunkter, "
                         "så det er de rigtige svar og ikke eksempler skrevet i hånden. Teksten er den, der står på "
                         "skærmen; den talte form siger tider og datoer, som man siger dem (\"klokken 22 25\", "
                         "\"den fjortende december\").",
        "scene": "{place}, {when}",
        "no_place": "En enhed uden placering",
        "asked": "Spørgsmål",
        "screens": "Skærmen ved \"hvad kan jeg se på himlen i aften?\", \"hvilken fase er månen i?\" og stjernekortet:",
        "sheet": "Gennemsynsark",
        "sheet_intro": "Alle tekster på dansk og engelsk, én linje hver. Skriv dit navn, din rolle (astronom, "
                       "naturfagslærer eller formidler) og datoen ud for de tekster, du har læst og godkendt, og "
                       "send arket tilbage – så kommer det ind i review.json. De andre 12 sprog er maskinoversat "
                       "fra engelsk.",
        "text": "Tekst", "key": "Nøgle", "by": "Gennemset af", "date": "Dato",
        "chapters": ["00-introduktion.md", "01-saadan-virker-det.md", "02-data-og-licenser.md", "03-til-gennemsynet.md",
                     "10-svarene.md", "11-gennemsynsark.md"],
        "names": ["Introduktion", "Sådan virker det", "Data og licenser", "Til gennemsynet", "Svarene", "Gennemsynsark"],
        "readme": "Vejledningen til Rumlæreren, for forældre, lærere og dem, der gennemser teksterne.",
    },
    "en": {
        "title": "The Space Teacher – a guide",
        "file": "space-teacher-guide.pdf",
        "answers": "The answers",
        "answers_intro": "This is what the teacher answers – worked out by the teacher itself for fixed places and "
                         "times, so these are its real answers and not examples written by hand. The text is what "
                         "the screen shows; the spoken form says times and dates the way people say them.",
        "scene": "{place}, {when}",
        "no_place": "A device with no location",
        "asked": "Question",
        "screens": "The screen for \"what can I see in the sky tonight?\", \"what phase is the Moon in?\" and the star map:",
        "sheet": "Review sheet",
        "sheet_intro": "Every text in Danish and English, one line each. Write your name, your role (astronomer, "
                       "science teacher or astronomy educator) and the date next to the texts you have read and "
                       "approved, and send the sheet back – it goes into review.json. The other 12 languages are "
                       "machine translated from English.",
        "text": "Text", "key": "Key", "by": "Reviewed by", "date": "Date",
        "chapters": ["00-introduction.md", "01-how-it-works.md", "02-data-and-licences.md", "03-for-reviewers.md",
                     "10-answers.md", "11-review-sheet.md"],
        "names": ["Introduction", "How it works", "Data and licences", "For reviewers", "The answers", "Review sheet"],
        "readme": "The guide to the Space Teacher, for parents, teachers and the people who review its texts.",
    },
}
#: what each question is called in the guide (the first phrase of its voc)
ASK = {"planet:jupiter": ("name_jupiter", "q_see"), "planet:mercury": ("name_mercury", "q_see"),
       "planet:uranus": ("name_uranus", "q_see")}


def write(path, text):
    os.makedirs(dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def first_phrase(lang, name):
    with open(join(ROOT, "locale", lang, f"{name}.voc"), encoding="utf-8") as f:
        return next(line.strip() for line in f if line.strip())


def question(lang, kind, s=None):
    """The question as someone would ask it: a golden utterance the teacher
    reads as ``kind``, else the first phrases of its word lists."""
    if s is not None:
        with open(join(ROOT, "test", "end2end", f"golden_utterances_{lang}.jsonl"), encoding="utf-8") as f:
            for line in f:
                said = json.loads(line)["utterance"]
                if s.what(said) == kind:
                    return said[:1].upper() + said[1:] + "?"
    if kind in ASK:
        name, see = ASK[kind]
        said = f"{first_phrase(lang, see)} {first_phrase(lang, name)}"
    else:
        said = first_phrase(lang, kind)
    return said[:1].upper() + said[1:] + "?"


def answers_page(short, L):
    lang = LANGS[short]
    out = [f"# {L['answers']}", "", L["answers_intro"], ""]
    for place, when, kinds in SCENES:
        s = transcript.make(lang, place, when)
        r = s._teacher().renderer
        name = transcript.PLACES[place][0] if place in transcript.PLACES else L["no_place"]
        stamp = time_value(r, FullDate(when.date(), year=True)).written + " · " + time_value(r, when).written
        out += [f"## {L['scene'].format(place=name, when=stamp)}", ""]
        for kind in kinds:
            a = s.sky_answer("", kind)
            out += [f"**{L['asked']}: \"{question(lang, kind, s)}\"**", ""]
            out += [f"> {w}  " for _, w in a.lines] + [""]
        s.shutdown()
    out += [L["screens"], "", "![](../screens/tonight-%s.svg)" % short, "", "![](../screens/moon-%s.svg)" % short, "",
            "![](../screens/map-%s.svg)" % short, ""]
    return "\n".join(out)


def screens():
    for short, lang in LANGS.items():
        s = transcript.make(lang, "kvistgaard", dt.datetime(2026, 12, 10, 20, 45, tzinfo=CPH))
        a = s.sky_answer("", "q_tonight")
        write(join(GUIDE, "screens", f"tonight-{short}.svg"), board.svg(a.board(4)))
        s.clock = dt.datetime(2026, 12, 19, 20, 45, tzinfo=CPH)
        a = s.sky_answer("", "q_moon_phase")
        write(join(GUIDE, "screens", f"moon-{short}.svg"), board.svg(a.board()))
        s.clock = dt.datetime(2026, 12, 10, 21, 30, tzinfo=CPH)
        a = s.sky_answer("", "q_map")
        write(join(GUIDE, "screens", f"map-{short}.svg"), board.svg(a.board()))
        s.shutdown()


def sheet_page(L):
    review = json.load(open(join(ROOT, "review.json"), encoding="utf-8"))
    out = [f"# {L['sheet']}", "", L["sheet_intro"], ""]
    for lang in ("da-DK", "en-US"):
        pack = json.load(open(join(ROOT, "locale", lang, "teacher.json"), encoding="utf-8"))
        out += [f"## {lang}", "", f"| {L['key']} | {L['text']} | {L['by']} | {L['date']} |", "|---|---|---|---|"]
        for key, text in pack.items():
            if key.startswith("_"):
                continue
            state = review.get(lang, {}).get(f"{key}.dialog", {})
            cell = (text if isinstance(text, str) else " / ".join(text)).replace("|", "\\|")
            out.append(f"| `{key}` | {cell} | {state.get('by') or ''} | {state.get('date') or ''} |")
        out.append("")
    return "\n".join(out)


def readme(short, L):
    links = "\n".join(f"{i}. [{n}]({c})" for i, (c, n) in enumerate(zip(L["chapters"], L["names"]), 1))
    return f"# {L['title']}\n\n{L['readme']}\n\n{links}\n\nPDF: [{L['file']}]({L['file']})\n"


def build_pdf(short, L):
    import markdown
    from weasyprint import HTML
    folder = join(GUIDE, short)
    parts = []
    for c in L["chapters"]:
        with open(join(folder, c), encoding="utf-8") as f:
            parts.append(markdown.markdown(f.read(), extensions=["tables"]))
    css = ("body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5pt;line-height:1.45}"
           "h1{page-break-before:always;color:#1E2735}h1:first-child{page-break-before:avoid}"
           "blockquote{border-left:4px solid #22a7f0;margin:0 0 0 .5em;padding-left:.8em;color:#333}"
           "table{border-collapse:collapse;font-size:8.5pt}td,th{border:1px solid #ccc;padding:3px 5px;vertical-align:top}"
           "img{width:100%;max-width:16cm}")
    html = f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(parts)}</body></html>"
    HTML(string=html, base_url=folder).write_pdf(join(folder, L["file"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true", help="also write the PDFs (pip install markdown weasyprint)")
    a = ap.parse_args()
    screens()
    for short, L in WORDS.items():
        write(join(GUIDE, short, L["chapters"][4]), answers_page(short, L))
        write(join(GUIDE, short, L["chapters"][5]), sheet_page(L))
        write(join(GUIDE, short, "README.md"), readme(short, L))
        if a.pdf:
            build_pdf(short, L)


if __name__ == "__main__":
    main()
