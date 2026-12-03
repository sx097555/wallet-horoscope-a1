#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line (at most 20 words) forecasting next week's horoscope
for a crypto wallet to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, and the task caps the line at 20 words. This program
asserts both limits before writing, so a bad edit fails loudly
instead of submitting an invalid entry.
"""

import os

ENTRY = (
    "Next week your lucky numbers are 0.0004, gas, and regret: "
    "you'll sell the pump, buy the dump, and blame Mercury."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main():
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert 1 <= len(words) <= MAX_WORDS, f"entry is {len(words)} words"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"words={len(words)} chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
