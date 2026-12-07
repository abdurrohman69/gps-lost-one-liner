#!/usr/bin/env python3
"""One-liner entry for "The GPS Has No Idea Where You Are".

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.
"""

import os

LINE = (
    "In 100 metres, turn left, then keep driving until one of us "
    "admits we are lost. It will not be me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
