"""Who has read the Space Teacher's texts through – review.json.

Every text the teacher says, shows or listens for has a line in review.json:
each key of locale/<lang>/teacher.json (named "<key>.dialog", as if it were
its own file), every .voc and .intent file, skill.json and controlpanel.json.
A text is reviewed when it has a reviewer ("by"), their role (one of
"_roles": an astronomer, a science teacher or someone who teaches astronomy
to the public, e.g. at a planetarium) and a date.

Until every text in every language is, the teacher is an alpha: the README,
the guide, PyPI, the control panel and the Emkay store say it isn't reviewed,
and only an alpha (vX.Y.ZaN) may be released – the workflow's "reviewed" job
stops anything else.

    python tools/review.py --left            # how many are left, per language
    python tools/review.py --left da-DK      # every text left in Danish
    python tools/review.py --check v0.1.0    # what the workflow runs on a tag
    python tools/review.py --sync            # add new texts, drop removed ones
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
REVIEW = ROOT / "review.json"
ROLES = ["astronomer", "science_teacher", "astronomy_educator"]
ABOUT = ("Every text the Space Teacher says, shows or listens for, and whether it has been read through. "
         "A text is reviewed when it has a reviewer ('by'), their role ('role': one of '_roles' – an "
         "astronomer, a science teacher, or someone who teaches astronomy to the public, e.g. at a "
         "planetarium) and a date. Languages other than da-DK and en-US are machine translated. Until "
         "every text in every language is reviewed, only alphas are released, and the README, PyPI, the "
         "control panel and the Emkay store say the teacher is not reviewed.")
ALPHA = re.compile(r"a\d+$")


def texts(lang: str) -> list:
    d = LOCALE / lang
    pack = json.loads((d / "teacher.json").read_text(encoding="utf-8"))
    names = [f"{k}.dialog" for k in pack if not k.startswith("_")]
    names += [p.name for p in d.iterdir() if p.suffix in (".voc", ".intent")]
    names += [n for n in ("skill.json", "controlpanel.json") if (d / n).exists()]
    return sorted(names)


def langs() -> list:
    return sorted(p.name for p in LOCALE.iterdir() if p.is_dir())


def load() -> dict:
    return json.loads(REVIEW.read_text(encoding="utf-8")) if REVIEW.exists() else {}


def sync() -> dict:
    """Every text in review.json – a new one as not reviewed, a reviewed one kept."""
    review = load()
    out = {"_about": ABOUT, "_roles": ROLES}
    for lang in langs():
        old = review.get(lang, {})
        out[lang] = {n: old.get(n, {"reviewed": False, "by": None, "role": None, "date": None}) for n in texts(lang)}
    REVIEW.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return out


def reviewed(state: dict) -> bool:
    return bool(state.get("reviewed") and state.get("by") and state.get("role") in ROLES and state.get("date"))


def left(review: dict, lang: str = None) -> list:
    return [f"{lg}/{name}" for lg, files in review.items() if not lg.startswith("_") and (lang in (None, lg))
            for name, state in files.items() if not reviewed(state)]


def check(tag: str) -> int:
    """0 when ``tag`` may be released: every text reviewed, or an alpha."""
    todo = left(load())
    if not todo:
        print("every text is reviewed")
        return 0
    if ALPHA.search(tag):
        print(f"::warning::{len(todo)} texts are not reviewed yet – {tag} is an alpha, marked as not reviewed")
        return 0
    print(f"::error::{len(todo)} texts are not reviewed yet, e.g. {todo[:5]} – only an alpha (vX.Y.ZaN) can go out")
    return 1


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--sync"]:
        sync()
    elif args[:1] == ["--check"] and len(args) == 2:
        sys.exit(check(args[1]))
    elif args[:1] == ["--left"]:
        review = load()
        if len(args) == 2:
            print("\n".join(left(review, args[1])))
        else:
            for lang in langs():
                print(f"{lang}: {len(left(review, lang))} of {len(review.get(lang, {}))} left")
    else:
        sys.exit(__doc__)
