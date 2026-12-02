#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a neglected houseplant to /output/entry.txt.
The line was hand-written and chosen by manual structured review against the
judge's five criteria (on-subject complaint, stakes, humour, voice, freshness).
"""

import os

LINE = (
    "You watered the garden, the lawn, the car and the driveway. "
    "I am the only thing in this house you keep alive on compliments."
)


def main():
    # Gate check: the entry must be a single line of 1-140 characters.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read the bytes back and verify they equal the expected bytes exactly.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written bytes do not match the expected entry")


if __name__ == "__main__":
    main()
