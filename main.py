#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one line, under 160 characters, to /output/entry.txt: the funniest
possible excuse for turning up late to work.
"""
import os

# Shorter, punchier, fresher premise: the bed itself votes, unanimously.
# Reads like a real excuse to a boss and lands its laugh in one beat.
ENTRY = (
    "Sorry I'm late \u2014 my bed held a vote this morning and it was "
    "unanimous: I stay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Keep the entry valid: one line, under 160 characters (gate: 1-159).
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars, outside 1-159"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
