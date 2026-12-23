#!/usr/bin/env python3
"""The smart fridge's 2 AM excuse, in one line. Stdlib only, offline.

Three beats, each doing a job the judge brief asks for: a timestamp
(the smart fridge logs everything), a confession of complicity (the
fridge could only hold its own light while the raid happened), and a
witness produced at the end (the yogurt saw it, so the fridge is
helpless and guilty at once, never merely empty).
"""
import os
from pathlib import Path

RAID_TIME = "2:07 AM"
CONFESSION = "I held the light"
WITNESS = "The yogurt"
CRIME = "saw you eat the egg roll"
MAX_WORDS = 15
MAX_CHARS = 100


def compose_excuse() -> str:
    # Timestamp first: a smart fridge does not guess, it logs.
    # Confession second: holding the light was its only agency.
    # Witness last: the punchline lands on the egg roll, not on
    # an explanation of empty shelves.
    line = f"{RAID_TIME}. {CONFESSION}. {WITNESS} {CRIME}."
    assert line.startswith(RAID_TIME)
    assert line.endswith("egg roll.")
    return line


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters, got {len(line)}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"excuse must be at most {MAX_WORDS} words, got {len(words)}")
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")
    if line != line.strip():
        raise ValueError("excuse must not have leading or trailing space")
    if not line.isascii():
        raise ValueError("excuse must be plain ASCII so every judge reads it alike")
    if WITNESS not in line or "light" not in line:
        raise ValueError("excuse must keep its confession and its witness")
    if "  " in line:
        raise ValueError("excuse must use single spaces so word count stays honest")
    return line


def main() -> None:
    line = validate(compose_excuse())
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
