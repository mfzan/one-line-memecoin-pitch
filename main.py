#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes the entry text -- an invented memecoin name plus one deadpan,
one-sentence pitch -- to /output/entry.txt, deterministically.
"""

import os

ENTRY = (
    "PocketLint is the first cryptocurrency backed by the full faith "
    "and credit of whatever was already in your jeans."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate allows 1 to 160 UTF-8 characters; refuse to write
    # anything outside it rather than shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
