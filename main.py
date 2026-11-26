"""Worst Superpower entry.

Writes a single one-line superpower to /output/entry.txt.
The line invents a power that is technically a superpower and
completely useless: silence that only works while screaming.
"""

import os

ENTRY = "I can become completely silent \u2014 but only while screaming."

MAX_CHARS = 140


def sanitize(line: str) -> str:
    """Collapse runs of whitespace and reject control characters."""
    cleaned = " ".join(line.split())
    if any(ord(ch) < 0x20 for ch in cleaned):
        raise ValueError("entry contains a control character")
    return cleaned


def main() -> None:
    line = sanitize(ENTRY)
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
