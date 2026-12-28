"""Entry for the office microwave rule competition.

Writes the polite popcorn rule to /output/entry.txt.
"""

import os

RULE = "Kindly stop the popcorn at its first quiet second; we came for lunch, not a butter-scented fire drill."


def validate(text: str) -> None:
    """Raise ValueError if text is invalid."""
    if not text:
        raise ValueError("text must not be blank")
    if not (1 <= len(text) <= 160):
        raise ValueError("text length must be between 1 and 160")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("text must not contain newlines, carriage returns, or tabs")
    if text != text.strip():
        raise ValueError("text must not have leading or trailing whitespace")


def main() -> None:
    """Validate RULE and write it to /output/entry.txt."""
    validate(RULE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE + "\n")


if __name__ == "__main__":
    main()
