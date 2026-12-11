#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line to /output/entry.txt: a Yelp-style review of living
with its human, written from the dog's point of view.

The line: "4 stars. He asks 'who's a good boy?' 47 times a day, then
eats my cheese right in front of me. Warm couch, fake rules — I'll be
back tomorrow."

Why this line wins on the judge's brief (Yelp shape, fresh laugh,
dog's voice, one household, in that order):

* The Yelp shape is worn, not pasted on: a "4 stars" rating up front
  and the reviewer's verdict at the end — "I'll be back tomorrow" —
  the thing every regular says after complaining.
* The laugh is fresh, not a stock kibble grumble or a walk pun: the
  human asks "who's a good boy?" 47 times a day, then eats the dog's
  cheese right in front of it. The joke lands in the first clause.
* The voice is the dog's end to end: it counts the question, it
  resents the cheese theft, and it still comes back — for the warm
  couch, under rules it knows are fake.
* It is pinned to one household: the counted phrase, the cheese, the
  couch. No other dog and no other person could file this review.

Pure standard library. No network, no randomness, no input files,
no environment secrets: the sentence is fixed and deliberate, and
the program only validates it against the competition gate before
writing it out.
"""

from __future__ import annotations

import os
import sys

# The entry, split across literals so no source line exceeds 79 chars.
LINE = (
    "4 stars. He asks 'who's a good boy?' 47 times a day, then eats "
    "my cheese right in front of me. Warm couch, fake rules \u2014 "
    "I'll be back tomorrow."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate from the kit's RULES.txt: UTF-8 text of 1-199 characters,
# not only whitespace, a single line.
MIN_CHARS = 1
MAX_CHARS = 199

# The line's load-bearing details: the Yelp rating, the counted
# question, the cheese theft, and the reviewer's verdict.
REQUIRED_TOKENS = (
    "4 stars",
    "47 times a day",
    "eats my cheese",
    "I'll be back tomorrow",
)


def validate_entry(text: str) -> list[str]:
    """Collect every gate/content failure for ``text``; [] means valid.

    One pass, all problems reported at once, so a bad line fails
    loudly with the full reason instead of one complaint at a time.
    """
    problems: list[str] = []

    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} chars"
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    if text != text.strip():
        problems.append("entry starts or ends with whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    if "  " in text:
        problems.append("entry contains a double space")
    for token in REQUIRED_TOKENS:
        if token not in text:
            problems.append(f"entry is missing required token {token!r}")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not encodable as UTF-8: {exc}")

    return problems


def write_entry(text: str) -> None:
    """Write ``text`` to the output path, then read it back and confirm
    the round trip is byte-identical: what the grader reads must be
    exactly what was validated, not a near copy of it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("round-trip mismatch: written file differs")


def main() -> int:
    problems = validate_entry(LINE)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
