"""Wallet horoscope for next week (make.fun program/v1 entry).

Writes a single-line, <=20-word horoscope to /output/entry.txt.
Stdlib only; no network, no input files.
"""

import os

# R1: one line, 19 words — Jupiter blesses the tiny bag, naps the big one,
# and the degen still sells both wrong. That is the whole horoscope.
ENTRY = (
    "Next week, Jupiter enters your portfolio: your smallest bag doubles, "
    "your biggest bag naps, and you sell both wrong."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert len(text.split()) <= 20, f"entry must be <=20 words, got {len(text.split())}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
