#!/usr/bin/env python3
"""Writes our one-sentence entry to the expected output file.

The joke itself is fixed by the contest submission, so this script
exists only to get it onto disk in the right shape: a single line,
inside the 1-240 character window, with no trailing newline.

Usage: python3 main.py
Output: /output/entry.txt
"""

from pathlib import Path

# The entry text. Kept whole here on purpose: the words are the
# submission, so splitting them apart would only invite a typo.
ENTRY_TEXT = (
    "My robot vacuum unionised with the mop, so now they only clean "
    "the rooms they like and the hallway is officially on strike."
)

DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 240


def validate(sentence: str) -> None:
    """Raise if the entry would break the contest's format rules."""
    length = len(sentence)
    if length < 1 or length > MAX_CHARS:
        raise ValueError(f"entry is {length} chars; must be 1-{MAX_CHARS}")
    if "\n" in sentence or "\r" in sentence:
        # A line break would split the one-sentence entry across lines
        # and fail the contest's single-line format check.
        raise ValueError(
            "entry must be exactly one line with no line breaks"
        )


def save(sentence: str, target: Path) -> None:
    """Write the sentence as UTF-8, exactly as given."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(sentence, encoding="utf-8")


def run() -> None:
    validate(ENTRY_TEXT)
    save(ENTRY_TEXT, DESTINATION)
    print(f"wrote {len(ENTRY_TEXT)}-character entry to {DESTINATION}")


if __name__ == "__main__":
    run()
