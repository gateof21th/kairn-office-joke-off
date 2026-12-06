#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes exactly one original office-life joke, a single sentence of
under 200 characters, to /output/entry.txt.

The joke: a narrator whose lunch keeps vanishing from the office
fridge solves the theft the corporate way — by relabelling the bag
with the one thing nobody at the company dares to touch.
"""

import os
import sys

# Revision 1: dropped the flat fridge-as-museum draft. The theft setup
# now pays off in a turn — the label "Q3 results" scares off the whole
# office, which says everything about the quarter.
# Revision 2: tightened the tail. "Nobody will go near it" was padded;
# the CEO being afraid to open the company's own results is a sharper,
# more visual final beat, and "asset" keeps it in corporate language.
JOKE = (
    "Someone kept stealing my lunch from the office fridge, so I "
    "labeled the bag 'Q3 Results,' and now it is the one asset even "
    "our CEO is afraid to open."
)

MAX_CHARS = 199  # gate: entry.txt must be 1..199 characters


def check(text: str) -> None:
    """Fail loudly if the text would not pass the competition gate."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    # Exactly one sentence: a single sentence-ending mark, at the end.
    body = text.rstrip()
    if not body.endswith("."):
        raise ValueError("entry must end with its one full stop")
    if sum(body.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    check(JOKE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
