#!/usr/bin/env python3
"""Hot Take entry: writes one controversial-but-true line about AI coding
agents to /output/entry.txt."""

import os

LINE = "AI coding agents did not replace junior developers, they turned every developer into one who cannot explain their own code."

assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
