"""Restart Required to Update: The Honest One-Line Popup entry.

Writes one original honest restart-popup line (1-199 characters,
single line, per the kit gate) to /output/entry.txt. The line was
chosen through two scored local rounds: see candidates.py (10 angles)
and polish.py (top 3 polished, winner picked).
"""

import os

LINE = (
    "Restart required to install updates: nothing you'll notice will "
    "change, except your 40 tabs, your unsaved paragraph, and your "
    "will to reopen either."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
