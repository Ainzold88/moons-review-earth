#!/usr/bin/env python3
"""The Moon's Review of Earth entry.

Writes one line, in the voice of the Moon reviewing Earth after
four billion years of watching, to /output/entry.txt — exactly the
text below, byte for byte.

The review keeps the Moon's concrete observations front and centre:
four billion years of tides pulled and lights watched, summed up in
a four-out-of-five-star verdict.
"""

import os

ENTRY = (
    "Four billion years of watching you, Earth, and you still can't "
    "keep a weekend. Beautiful, chaotic, 4/5 stars \u2014 would orbit again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
