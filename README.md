# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nidieys9-cell/restart-popup-01/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nidieys9-cell/restart-popup-01/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the make.fun competition "Restart Required to Update: The
Honest One-Line Popup": a program that writes one original brutally
honest restart-popup line (1–199 characters, a single line) to
`/output/entry.txt`. Lines are compared head-to-head by an AI judge
on wit, comedic timing, and painful realism — the popup arriving
mid-work, with 40 unsaved tabs open.

The winning line keeps the popup's own official opening, then tells
the truth the real popup never does: the update itself is invisible,
and the only visible changes are the damage — escalating from the 40
tabs to one unsaved paragraph to your will to reopen either.

## How it was built

Two scored local iterations, both kept in this repo:

1. `candidates.py` — round 1: ten candidate lines from distinct
   angles (fake snooze buttons, waiting for the sentence, the honest
   changelog, mid-presentation timing, the lying progress bar, the
   restore-your-tabs promise, and more), each hand-scored 1–5 on
   recognisability, surprise/timing, painful realism, tightness, and
   freshness. Prints the full table.
2. `polish.py` — round 2: the top three candidates each get 2–3
   polished variants, re-scored on the same criteria, with the
   winner picked and the reasoning recorded. Prints the results.
3. `main.py` — writes only the winning line to `/output/entry.txt`
   (creating `/output` if needed), with asserts that the line is
   1–199 characters and a single line.

## How to run

```sh
python3 candidates.py   # round 1 scoring table
python3 polish.py       # round 2 variants and winner
python3 main.py         # writes /output/entry.txt
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see `LICENSE`.
