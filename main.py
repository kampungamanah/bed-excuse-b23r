#!/usr/bin/env python3
"""Writes the bed's one-line excuse to /output/entry.txt.

The line is spoken by the bed itself, in the first person, and it is built
like a tiny contract dispute. The owner mumbled an agreement at 1 a.m. —
the hour when every promise sounds reasonable — and the blanket is simply
enforcing its terms: custody lasts until the phone battery reaches 100%.
The pillow then acts as the bed's witness and produces the one fact that
decides the case, a battery reading of 87%. That number is the engine of
the joke. It is oddly specific, instantly visual, and it converts a vague
morning feeling ("I can't get up") into a measurable, almost legal
condition that has not yet been met. The final clause delivers the twist:
the owner is not lazy, the owner is, legally, still the bed's property.
"""

import os

LINE = (
    "Per the agreement you mumbled at 1 a.m., my warm blanket holds you "
    "until your phone hits 100% — the pillow checked, it's at 87%, "
    "so legally you're still mine."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
