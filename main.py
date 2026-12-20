"""Houseplant one-liner entry for make.fun.

Writes a single line — told from the point of view of a houseplant
mislabeled "basil" and repeatedly pinched for pesto until it stops
making leaves — to /output/entry.txt, subject to the bounty gate
of 1-160 characters on exactly one line.
"""

import os

LINE = "You labeled my pot \"basil\" and keep pinching me for pesto; I have stopped making leaves."
OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line):
    """Check that line satisfies the one-line entry gate.

    Returns the validated line unchanged so callers can chain it;
    raises ValueError with a specific reason on any violation.
    """
    if not isinstance(line, str):
        raise ValueError(f"entry must be a string, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line (no newline/carriage return)")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry length must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    return line


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
