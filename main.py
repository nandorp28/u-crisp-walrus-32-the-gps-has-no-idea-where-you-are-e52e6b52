#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one line of GPS dialogue to /output/entry.txt.
"""

import os

ENTRY = "I asked all nine satellites where you are and they all said \u2018not it\u2019, so I have decided you are home \u2014 welcome back, turn left."


def main():
    # Gate guard: the sealed scorer needs 1-200 chars, one line, not blank.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
