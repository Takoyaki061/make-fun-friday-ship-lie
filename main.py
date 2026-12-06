#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes a single line -- the most convincing lie a developer tells
themselves right before shipping on a Friday -- to /output/entry.txt.

Python 3.13 standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "I'm on call this weekend anyway, so if it explodes "
    "I'll quietly fix it before anyone notices."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
