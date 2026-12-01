#!/usr/bin/env python3
"""Release Notes From Real Life — one-line changelog entry for make.fun.

Writes a single brutally honest changelog line about an everyday habit
to /output/entry.txt. Deterministic: no network, no randomness.
"""

import os

LINE = "v2.1: Snooze limit raised from 3 to 9. Wake-up time unchanged: 11:47 a.m. (BUG-204, closed as designed)"

# The gate accepts 1-160 characters; refuse to write an over-long line
# rather than submit an entry the scorer would mark invalid.
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
