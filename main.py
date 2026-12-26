#!/usr/bin/env python3
"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Writes the umbrella's own one-sentence excuse to /output/entry.txt.
"""

import os

ENTRY = (
    "I flipped inside out because the wind offered me a promotion to kite, "
    "and I was already late for your meeting across the puddle anyway."
)


def main() -> None:
    # Gate check, mirroring the competition gate: UTF-8 text of 1-200
    # characters, not only whitespace, exactly one sentence.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
