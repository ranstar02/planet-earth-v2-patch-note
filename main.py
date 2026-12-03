#!/usr/bin/env python3
"""Write one Planet Earth v2.0 patch note to /output/entry.txt."""

ENTRY = "Fixed: the elevator 'close door' button now closes the door; in v1.0 it was decorative and pressed only for morale."


def main():
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit(f"ENTRY must be 1-180 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("ENTRY must be a single line")
    if not ENTRY.strip():
        raise SystemExit("ENTRY must not be only whitespace")

    paths = ["/output/entry.txt", "./output/entry.txt"]
    written = None
    for path in paths:
        try:
            import os
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write /output/entry.txt or ./output/entry.txt")

    with open(written, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"written to: {written}")


if __name__ == "__main__":
    main()
