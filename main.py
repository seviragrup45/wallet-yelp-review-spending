#!/usr/bin/env python3
"""A one-line Yelp review written by a wallet about its owner."""

import os
import sys
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Loyal wallet, exhausted: I haul their receipts and loyalty cards "
    "all month, then payday vanishes by midnight on snacks, rides and "
    "'one tiny upgrade' — do not recommend without a savings plan."
)


def validate(entry: str) -> str:
    """Return the entry unchanged if it obeys the one-line length rules."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    return entry


def main() -> int:
    entry = validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"characters: {len(entry)}")
    print(f"written to: {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
