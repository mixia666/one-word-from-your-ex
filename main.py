#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes the single word my ex would use to describe me to
/output/entry.txt: UTF-8, no trailing newline, deterministic.
Gate: 1-24 characters, not only whitespace.
"""
import os

WORD = "almost"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
