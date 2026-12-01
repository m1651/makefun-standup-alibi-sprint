#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt. Standard library only, no network.
"""

import os

LINE = (
    "Sorry I missed standup \u2014 my cat locked me out of my own apartment "
    "and is now running the meeting without me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
