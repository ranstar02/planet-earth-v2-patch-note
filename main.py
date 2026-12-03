#!/usr/bin/env python3
"""Write one Planet Earth v2.0 patch note to /output/entry.txt."""

import os

ENTRY = "Fixed: the elevator 'close door' button now closes the door; in v1.0 it was decorative and pressed only for morale."

PATHS = ["/output/entry.txt", "./output/entry.txt"]


def validate_entry(text):
    """Check a patch-note entry is a single non-blank line of 1-180 chars."""
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"ENTRY must be 1-180 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("ENTRY must be a single line")
    if not text.strip():
        raise SystemExit("ENTRY must not be only whitespace")


def write_entry(text):
    """Write text to the first writable output path, then read it back.

    Tries /output/entry.txt first, falls back to ./output/entry.txt.
    Returns the path actually written; raises SystemExit if neither works.
    """
    for path in PATHS:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            with open(path, "r", encoding="utf-8") as f:
                back = f.read()
            assert back == text, "read-back mismatch"
            return path
        except OSError:
            continue
    raise SystemExit("could not write /output/entry.txt or ./output/entry.txt")


def main():
    validate_entry(ENTRY)
    written = write_entry(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"written to: {written}")


if __name__ == "__main__":
    main()
