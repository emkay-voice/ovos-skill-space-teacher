# For reviewers

The texts need reading through by an **astronomer**, a **science teacher** or
someone who **teaches astronomy to the public** (at a planetarium, say). Until
every text in every language has a reviewer, a role and a date, the teacher
is an alpha. The README, PyPI, the control panel and the Emkay store say "Not
reviewed yet", and the workflow's `reviewed` job stops every release that
isn't an alpha (`vX.Y.ZaN`).

## What to check

- That the answers are **right**: see the chapter "The answers", worked out by
  the teacher itself for Kvistgård, Tromsø and a device with no location, and
  compare with an almanac or a planetarium program.
- That the **words** make sense to a child, and don't claim more than the
  arithmetic can carry ("at about …", "if the sky is clear").
- That the **safety text** about the Sun is good enough.
- That the **machine translated** languages make sense. Someone who speaks the
  language can correct them.

## How it is written down

Every text has a line in `review.json`:

```json
"en-US": {"meteors_what.dialog": {"reviewed": true, "by": "Name", "role": "astronomer", "date": "2027-01-15"}}
```

The role is one of `astronomer`, `science_teacher` or `astronomy_educator`.
`python tools/review.py --left` shows what is left. The review sheet (chapter
11) has every Danish and English text on a line of its own, so it can be
printed and filled in.
