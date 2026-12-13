"""Write a game character's Yelp review of their player to /output/entry.txt.

One line, at most 199 characters, English, star-rating energy, one concrete
player habit. Deterministic, no network.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 199

LINE = (
    "★☆☆☆☆ He skipped my tragic backstory, looted my mother's grave for "
    "3 gold, then died to the same tutorial slime 14 times — would not "
    "be controlled again.\n"
)


def validate_line(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text.strip().count("\n") != 0:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main():
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
