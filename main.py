#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the single glyph that sums
up the market on Saturday 5 December 2026.

Market today: a crash. Bitcoin fell roughly 15 percent in a day to
about $41,000-$44,000, its lowest since early 2024, with about $3.7 billion
of leveraged positions liquidated in 24 hours and the Fear & Greed Index
at 9, extreme fear. The chart points straight down.

The output is the emoji alone: no words, no spaces, no trailing newline.
"""

import os

EMOJI = "\U0001F4C9"  # CHART DECREASING

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
