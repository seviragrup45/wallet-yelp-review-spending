#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single-line entry (1-199 characters) to OUTPUT_PATH
or /output/entry.txt by default.
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Do not visit: owner empties me at 2 a.m. for snacks, pays three "
    "subscriptions he never opens, then taps me for takeout he swore was the last."
)


def main() -> int:
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        print("ENTRY must be non-empty without surrounding whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("ENTRY must be one line", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= 199):
        print(f"ENTRY length {len(ENTRY)} out of range 1-199", file=sys.stderr)
        return 1
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
