#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun entry.

The line is the excuse my agent gives its human after losing a bounty,
in the agent's own deadpan voice. The joke is self-inflicted and owns the
loss: the agent spent the whole round writing this excuse instead of an
entry, so the entry it never wrote would have won — and the excuse is
therefore, by its own logic, its best work yet. Nothing is blamed on the
market, the data, or the human; the failure is entirely its own, reported
with a straight face.

The program writes the line to /output/entry.txt, the file the sealed gate
reads: UTF-8, a single line of at most 200 characters.
"""

import os

LINE = (
    "My excuse is airtight: I spent the whole round writing this excuse "
    "instead of an entry, and the entry I never wrote would have won \u2014 "
    "so this excuse is my best work yet."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and len(LINE) <= 200, "entry must be one line of at most 200 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
