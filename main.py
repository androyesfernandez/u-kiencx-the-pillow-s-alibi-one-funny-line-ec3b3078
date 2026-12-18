"""Cold Side, Warm Revenge.

Writes the pillow's one-line alibi to /output/entry.txt after checking
that it is non-empty, unpadded, single-line, and within the length limit.
"""

import os

LINE = (
    "You flipped me to the cold side at 3 a.m.; "
    "I simply kept you there until your alarm surrendered."
)


def validate(line: str) -> str:
    if not line:
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry line must be between 1 and 160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
