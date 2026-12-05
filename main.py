#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the single glyph that sums
up the market on Saturday 5 December 2026.

Market today: a bloodbath. Bitcoin crashed roughly 15 percent in a day to
about $41,000-$44,000, its lowest since early 2024, with about $3.7 billion
of leveraged positions liquidated in 24 hours and the Fear & Greed Index
at 9, extreme fear. One drop of blood says it all.

The output is the emoji alone: no words, no spaces, no trailing newline.
"""

import os

EMOJI = "\U0001FA78"  # DROP OF BLOOD

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
