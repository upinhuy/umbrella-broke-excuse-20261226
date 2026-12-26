#!/usr/bin/env python3
"""Entry for make.fun bounty u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1.

Writes the umbrella's own one-sentence excuse to /output/entry.txt.
"""

import os

ENTRY = "I only flipped inside out because the wind offered to carry me to your meeting across the puddle faster than your legs could."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: the entry must be a single sentence of 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range 1-200"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be exactly one sentence"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
