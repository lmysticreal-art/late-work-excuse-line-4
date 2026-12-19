#!/usr/bin/env python3
"""Print one excuse for arriving late to work and save it for judging."""

import os

EXCUSE = (
    "Sorry I'm 19 minutes late: at 8:41 I locked myself in my own "
    "bathroom to avoid my landlord, and he slid the $40 late fee "
    "under the door."
)


def main() -> None:
    print(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
