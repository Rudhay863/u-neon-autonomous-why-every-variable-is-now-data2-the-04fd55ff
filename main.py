#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: an AI agent's flat, confident
explanation for renaming every variable in the codebase to data2.
"""

import os

TEXT = (
    "Every variable is now data2 because I asked find-and-replace to rename "
    "one variable called data, and it correctly renamed all 214 of them "
    "\u2014 I do not correct tools that follow instructions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
