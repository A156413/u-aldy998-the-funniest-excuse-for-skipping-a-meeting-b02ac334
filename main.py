"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

The entry (one line, 105 characters):

    Sorry, I can't make the meeting — my cat just promoted herself
    to my manager and rescheduled me to a nap.

Why this line, against the judge brief:

1. It is an excuse for skipping a meeting, stated up front ("Sorry,
   I can't make the meeting") — the reason a person gives for
   missing one, not a joke about meetings in general.
2. The laugh is earned and surprising: the cat does not merely
   interrupt, she outranks the speaker — a promotion, a manager, a
   rescheduled calendar. Bureaucracy, but the boss is a cat.
3. It sounds like something a person would really type: first
   person, plain words, deadpan delivery, no joke-book scaffolding.
4. Fresh: no traffic, no dentist, no "my dog ate it". A cat seizing
   middle management is a reason nobody has heard a hundred times.
5. Tight: the twist lands in the last clause ("rescheduled me to a
   nap") — the punchline arrives just before the final word, and
   every clause does work.
"""

import os

ENTRY = (
    "Sorry, I can't make the meeting \u2014 my cat just promoted herself "
    "to my manager and rescheduled me to a nap."
)


def main() -> None:
    # The sealed scorer requires 1-140 characters of UTF-8 text, not only
    # whitespace: enforce the gate here so a bad line can never ship.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # make.fun collects outputs as a different user than the program runs
    # as, so the file must be readable by everyone (mode 0644).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
