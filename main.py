#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes the single word my ex would use to describe me to
/output/entry.txt: UTF-8, no trailing newline, deterministic.
Gate: 1-24 characters, not only whitespace.
"""
import os

# Revision note: the first draft used "forgettable" — a plain insult, and
# meanness for its own sake does not sting. "almost" is the sharper word:
# almost the one, almost enough, almost. It is wistful rather than cruel,
# lands instantly, and hurts precisely because it is nearly a compliment.
WORD = "almost"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # newline="" plus an explicit write keeps the file at exactly the word:
    # UTF-8, no trailing newline, byte-identical on every run.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
