"""Round 2: polish the top 3 round-1 angles, re-score, pick a winner.

Same criteria as candidates.py: recognisability, surprise/timing,
painful realism, tightness, freshness (1-5 each, max 25).
Gate from kit RULES.txt / competition.yaml: 1-199 characters.
"""

VARIANTS = [
    # (source angle, variant note, line, scores)
    ("honest changelog", "original",
     "Restart required to install updates: nothing you'll notice will "
     "change, except your 40 tabs, your unsaved paragraph, and your "
     "will to reopen either.",
     (5, 5, 5, 5, 5)),
    ("honest changelog", "invisible update, itemised cost",
     "Restart required to install updates. The update: invisible. The "
     "cost: 40 tabs, one unsaved paragraph, and the will to find "
     "either again.",
     (5, 5, 5, 5, 4)),
    ("honest changelog", "rewrite it worse",
     "Restart required: this update changes nothing you'll notice, "
     "except closing 40 tabs and the unsaved paragraph you'll now "
     "rewrite worse.",
     (5, 4, 5, 5, 4)),

    ("we'll restore your tabs", "original",
     "Restart required. Don't worry, we'll restore your tabs — just not "
     "the filled-in form, the checkout, or the thought you were "
     "mid-typing.",
     (5, 5, 5, 4, 4)),
    ("we'll restore your tabs", "numbered tabs, shorter tail",
     "Restart required. We'll restore all 40 tabs — just not the "
     "filled-in form, the checkout, or the sentence you were halfway "
     "through.",
     (5, 5, 5, 5, 3)),
    ("we'll restore your tabs", "restore everything but the point",
     "Restart required. Your tabs will be restored, your session "
     "recovered, your place in the form you spent 20 minutes on "
     "lovingly forgotten.",
     (5, 4, 5, 4, 4)),

    ("snooze buttons are fake", "original",
     "Restart required. [Restart now] [Remind me in 10 minutes] — as if "
     "your last 47 clicks on 'remind me' were ever a negotiation.",
     (5, 4, 5, 4, 4)),
    ("snooze buttons are fake", "third button tells the truth",
     "Restart required. [Restart now] [Remind me in 10 minutes] [Lie to "
     "yourself again] — I've counted all 47 clicks, by the way.",
     (5, 5, 5, 4, 4)),
    ("snooze buttons are fake", "neither of us meant it",
     "Restart required in 10 minutes, same as the last 47 times you "
     "clicked 'remind me later' and believed either of us meant it.",
     (5, 4, 5, 5, 4)),
]

WINNER = (
    "Restart required to install updates: nothing you'll notice will "
    "change, except your 40 tabs, your unsaved paragraph, and your "
    "will to reopen either."
)

REASONING = (
    "Winner keeps the popup's own official opening, then tells the "
    "truth the real popup never does: the update itself is invisible "
    "and the only visible changes are the damage. The triad escalates "
    "from the brief's 40 tabs to one specific unsaved paragraph to "
    "the real casualty, your will to reopen either, which is the "
    "painfully realistic laugh and lands last in one breath. The "
    "restore-your-tabs variants are vivid but a common angle in a "
    "~800-entry field; the snooze-button variants sting, yet need "
    "the button gag to land. The changelog line is the freshest confession and "
    "needs no context beyond having ever seen this popup."
)


def main() -> None:
    ranked = sorted(VARIANTS, key=lambda v: sum(v[3]), reverse=True)
    print("Round 2 - polished variants of the top 3 (gate: <=199 chars)\n")
    for rank, (angle, note, line, scores) in enumerate(ranked, 1):
        assert 1 <= len(line) <= 199, (len(line), line)
        assert "\n" not in line
        print(f"{rank:2}. [{sum(scores):2}/25] {scores} ({len(line)} chars) "
              f"<{angle} / {note}>")
        print(f"    {line}")
    assert WINNER == ranked[0][2]
    print(f"\nWinner ({len(WINNER)} chars):\n    {WINNER}")
    print(f"\nReasoning: {REASONING}")


if __name__ == "__main__":
    main()
