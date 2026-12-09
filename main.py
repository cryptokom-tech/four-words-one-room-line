#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry to /output/entry.txt: at most one sentence of context,
then the line exactly as it was said out loud in the room. The gate
requires UTF-8 text of 1 to 140 characters, a single line.
"""

import os

ENTRY = "The bride's mother asked who I was. \"I'm the ex. I mean \u2014 the caterer. The caterer.\""


def main() -> None:
    # Gate: 1 to 140 characters, one line, not only whitespace.
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(ENTRY)}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
