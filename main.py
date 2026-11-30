#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt. Pure standard library, deterministic.
"""

import os

LINE = (
    "My gym bag is packed, my shoes are on, and my couch just whispered "
    "'one more episode' in a voice I trust more than my own willpower."
)

MAX_CHARS = 200


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    assert text.strip() == text and text, "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
