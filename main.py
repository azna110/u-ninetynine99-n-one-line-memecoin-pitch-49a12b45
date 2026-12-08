#!/usr/bin/env python3
"""One-Line Memecoin Pitch: UNREAD ($UNRD).

Writes a single invented memecoin pitch (1-160 characters) to
/output/entry.txt. Deterministic: the text is a fixed constant, with no
wall clock and no randomness, so every run writes the same bytes.
"""

import os
import sys

PITCH = (
    "UNREAD ($UNRD): Backed 1:1 by the 47,000 unread emails in your inbox "
    "\u2014 finally, your procrastination has a market cap."
)

# The sealed gate: /output/entry.txt must be 1-160 characters of UTF-8
# text, not only whitespace. Refuse to write anything outside the gate.
MIN_CHARS = 1
MAX_CHARS = 160


def main() -> None:
    if not MIN_CHARS <= len(PITCH) <= MAX_CHARS or not PITCH.strip():
        print(
            f"pitch is {len(PITCH)} chars, outside the 1-160 gate",
            file=sys.stderr,
        )
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
