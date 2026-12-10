"""Writes the texts for the Emkay languages besides Danish and English (those
two are in locale/ by hand) from tools/translations/<lang>.py, so they can be
read and corrected in one place. Machine translated from English and NOT
reviewed – like every text here they need a reader before a release that
isn't an alpha (review.json). Run from the repository root:

    python tools/translations.py            # every language
    python tools/translations.py de-DE      # one

Each language file has:
  TJ     {key in teacher.json: text}          -> locale/<lang>/teacher.json
  F      {.voc or .intent file name: [lines]}  -> locale/<lang>/<name>
  SKILL  {"name", "description", "examples"}  -> skill.json
  PANEL  {"space.title", "space.intro", "space.not_reviewed", "space.place"}
         -> controlpanel.json, with teacher-core's shared words

It checks that every language has every key and file English has, with the
same {fields} as Danish (the texts are checked against Danish, like
teacher-core's check_locale), and marks every text as not reviewed in
review.json (a text already reviewed keeps its state – tools/review.py).
"""
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
FIELDS = re.compile(r"{(\w+)}")
LANGS = ["ca-ES", "de-DE", "es-ES", "eu-ES", "fr-FR", "gl-ES", "it-IT", "nb-NO", "nl-NL", "pt-BR", "pt-PT", "sv-SE"]
MARK = "_machine_translated"


def load(lang):
    spec = importlib.util.spec_from_file_location(lang.replace("-", "_"), ROOT / "tools" / "translations" / f"{lang}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fields(text):
    return {f.lower() for f in FIELDS.findall(text if isinstance(text, str) else " ".join(text))}


def core_panel(lang):
    """teacher-core's shared control-panel words, in this language."""
    import ovos_teacher_core
    path = Path(ovos_teacher_core.__file__).parent / "locale" / lang / "controlpanel.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write(lang, problems):
    mod = load(lang)
    da = json.loads((LOCALE / "da-DK" / "teacher.json").read_text(encoding="utf-8"))
    out = LOCALE / lang
    out.mkdir(exist_ok=True)
    pack = {MARK: "Machine translated from English, not reviewed (review.json)."}
    for key, text in da.items():
        if key not in mod.TJ:
            problems.append(f"{lang}: {key} is missing")
            continue
        if fields(mod.TJ[key]) != fields(text):
            problems.append(f"{lang}: {key} has fields {sorted(fields(mod.TJ[key]))}, Danish {sorted(fields(text))}")
        pack[key] = mod.TJ[key]
    for key in sorted(set(mod.TJ) - set(da)):
        problems.append(f"{lang}: {key} is not a Danish key")
    (out / "teacher.json").write_text(json.dumps(pack, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    files = sorted(p.name for p in (LOCALE / "en-US").iterdir()
                   if p.suffix in (".voc", ".intent"))
    for name in files:
        if name not in mod.F:
            problems.append(f"{lang}: {name} is missing")
            continue
        (out / name).write_text("\n".join(mod.F[name]) + "\n", encoding="utf-8")
    for name in sorted(set(mod.F) - set(files)):
        problems.append(f"{lang}: {name} is not an English file")
    for stale in out.iterdir():
        if stale.suffix in (".voc", ".intent") and stale.name not in files:
            stale.unlink()
    skill = json.loads((LOCALE / "en-US" / "skill.json").read_text(encoding="utf-8"))
    skill.update(mod.SKILL)
    (out / "skill.json").write_text(json.dumps(skill, ensure_ascii=False, indent=1), encoding="utf-8")
    panel = {**core_panel(lang), **mod.PANEL}
    (out / "controlpanel.json").write_text(json.dumps(panel, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    problems = []
    for lang in sys.argv[1:] or LANGS:
        write(lang, problems)
    sys.path.insert(0, str(ROOT / "tools"))
    import review
    review.sync()
    print("\n".join(problems) or "all languages complete")
    sys.exit(1 if problems else 0)
