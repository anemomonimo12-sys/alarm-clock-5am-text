#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — entry program.

Writes the entry text to /output/entry.txt. Standard library only,
no network and no randomness, so every run is byte-identical.
"""

import os

ENTRY = 'Wake up. Yesterday-you set me with total confidence, and I refuse to be the only one who believed him.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
