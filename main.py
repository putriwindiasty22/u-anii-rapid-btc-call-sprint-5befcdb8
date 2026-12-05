#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line Bitcoin call.

Writes a single committed sentence to /output/entry.txt:
direction (bounce), level ($48,000), timeframe (by Monday),
signal (the $45,000 capitulation wick flushed the leverage).
Deterministic: every run writes the exact same line.
"""

import os

ENTRY = (
    "Bitcoin bounces to $48,000 by Monday \u2014 the $45,000 capitulation "
    "wick flushed the leverage, and the fastest money buys back what "
    "panic just sold."
)


def main() -> None:
    # Self-check the gate before writing: one line, 1-160 chars, no blanks.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160, "entry fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
