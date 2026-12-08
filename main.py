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

MAX_CHARS = 160


def validate_entry(line: str) -> str:
    """Enforce the bounty contract: one non-empty line, at most
    MAX_CHARS characters. Raises ValueError (not assert, so the check
    cannot be silenced by running Python with -O). The entry text
    itself is never altered."""
    text = line.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
