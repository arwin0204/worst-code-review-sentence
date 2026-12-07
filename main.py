#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes a single line (the worst sentence you could hear in a code
review) to /output/entry.txt. Deterministic, standard library only,
no network access, no input files read.
"""

import os

ENTRY = (
    "I approved your pull request after reading the first 40 lines, "
    "and since the diff is 2,000 lines long, let's both pretend the "
    "rest is fine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
