#!/usr/bin/env python3
"""The Funniest Deadline Excuse — one line, 98 characters.

Writes the excuse to /output/entry.txt, exactly as the line reads,
no trailing newline.
"""

import os

LINE = "Locked myself in the stairwell for two hours. Finished the report, though. Still in the stairwell."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
