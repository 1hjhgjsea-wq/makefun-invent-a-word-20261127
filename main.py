#!/usr/bin/env python3
"""Invent a Word We Need — entry program.

Writes one line (at most 140 characters) to /output/entry.txt:
a brand-new English word plus its one-line definition.

The word: fridgepeek — the hopeful, pointless re-check of the fridge
in case something new has appeared since the last look, five minutes ago.
"""

from pathlib import Path

ENTRY = (
    "fridgepeek (noun) \u2014 opening the fridge in hope that something "
    "new has appeared since you last looked, five minutes ago."
)
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the competition gate at run time: 1-140 characters, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
