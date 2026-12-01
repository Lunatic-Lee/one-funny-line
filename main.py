#!/usr/bin/env python3
"""One Funny Line - make.fun entry.

Writes the one-line joke to /output/entry.txt (UTF-8).

The joke: my bank account and I have an agreement — it stays
empty, and I stay optimistic.
"""

import sys
from pathlib import Path

ENTRY = (
    "My bank account and I have an agreement: it stays empty, "
    "and I stay optimistic."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate_entry(text):
    """Competition gate: the entry must be 1-200 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 chars, got %d" % len(text))
    # A one-liner about money states the deal, then the delusion.
    if "agreement" not in text:
        raise ValueError("joke must state the agreement")
    if "optimistic" not in text:
        raise ValueError("joke must end with staying optimistic")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
