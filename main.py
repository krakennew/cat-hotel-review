"""Entry for Cat Hotel Review: One Line, No Mercy (make.fun).

Writes one line - a cat's one-line hotel review of its human - to
/output/entry.txt. Standard library only, deterministic: every run
writes the exact same bytes.

The line is self-checked against the competition gate before it is
written: 1-159 characters, not only whitespace, a single line.
"""

import os

REVIEW = "Five stars for the heated blanket and the lap concierge — one star off: housekeeping vacuums during my nap."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    line = REVIEW.strip()
    if not 1 <= len(line) <= 159 or not line.strip() or "\n" in line:
        raise ValueError("review fails the 1-159 character single-line gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
