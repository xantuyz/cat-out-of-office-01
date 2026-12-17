"""Cat's Out-of-Office: write the cat's one-line auto-reply to entry.txt."""

import os
import sys

LINE = (
    "Auto-reply from the cat: my human is on vacation. "
    "For urgent matters, slide a dead mouse under the door; "
    "I'll treat it as a formal attachment."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_line(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")


def main():
    check_line(LINE)
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
