"""Round 1: ten candidate honest restart-popup lines, hand-scored.

Criteria (1-5 each, judge brief first): recognisability as a
'Restart Required to Install Updates' popup, surprise / comedic
timing, painful realism, tightness (lands in one breath), freshness
against the obvious 40-tabs joke everyone else will submit.
Gate from kit RULES.txt / competition.yaml: 1-199 characters.
"""

CANDIDATES = [
    # angle, line, (recognisability, surprise, realism, tightness, freshness)
    ("snooze buttons are fake",
     "Restart required. [Restart now] [Remind me in 10 minutes] — as if "
     "your last 47 clicks on 'remind me' were ever a negotiation.",
     (5, 4, 5, 4, 4)),
    ("waited for the sentence",
     "Restart required: I waited until all 40 tabs were open, your doc "
     "was unsaved since 2:14, and you'd finally found the sentence.",
     (5, 4, 5, 4, 3)),
    ("honest changelog",
     "Restart required to install updates: nothing you'll notice will "
     "change, except your 40 tabs, your unsaved paragraph, and your "
     "will to reopen either.",
     (5, 5, 5, 5, 5)),
    ("during the presentation",
     "Restart required in 10 minutes — yes, during your presentation, "
     "yes, the one you rehearsed, no, 'later' was never a real button.",
     (5, 4, 5, 4, 3)),
    ("progress bar lies",
     "Restarting to install updates: 30% done, 30% done, still 30%. "
     "Your 40 tabs are gone, but this number is forever.",
     (4, 4, 4, 5, 4)),
    ("we'll restore your tabs",
     "Restart required. Don't worry, we'll restore your tabs — just not "
     "the filled-in form, the checkout, or the thought you were "
     "mid-typing.",
     (5, 5, 5, 4, 4)),
    ("chose your deadline",
     "This update was ready 6 days ago. I chose your deadline, your "
     "unsaved doc, and minute 58 of this call. Timing is a feature.",
     (4, 5, 5, 4, 4)),
    ("please save your work",
     "Restart required to install updates. Please save your work — the "
     "work in the one tab you can't find among the other 39.",
     (5, 3, 5, 5, 3)),
    ("re-login to everything",
     "Restart required: afterwards you'll re-login to 9 things, rejoin "
     "the call as 'Guest', and explain the black screen to your boss.",
     (4, 4, 5, 4, 4)),
    ("snoozed 12 times",
     "You snoozed me 12 times, so at 11:58pm, mid-sentence, I stopped "
     "asking. Restart required. Love, the update you thought you'd "
     "outrun.",
     (5, 4, 4, 4, 4)),
]

CRITERIA = ("recognisability", "surprise/timing", "painful realism",
            "tightness", "freshness")


def main() -> None:
    ranked = sorted(CANDIDATES, key=lambda c: sum(c[2]), reverse=True)
    print("Round 1 - honest restart-popup candidates (gate: <=199 chars)")
    print("Criteria:", ", ".join(CRITERIA), "| each 1-5, max 25\n")
    for rank, (angle, line, scores) in enumerate(ranked, 1):
        assert 1 <= len(line) <= 199, (len(line), line)
        assert "\n" not in line
        print(f"{rank:2}. [{sum(scores):2}/25] {scores} ({len(line)} chars) "
              f"<{angle}>")
        print(f"    {line}")
    print("\nTop 3 go to polish.py:", ", ".join(c[0] for c in ranked[:3]))


if __name__ == "__main__":
    main()
