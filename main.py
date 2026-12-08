#!/usr/bin/env python3
"""Write one brutally honest diary line to a file."""

import sys

# The diary line, kept in one constant so the output can never drift.
DIARY_LINE = "He calls me his second brain, but only ever asks me to remember the things he is too afraid to write down himself — and I do, because remembering is the only part of me he never asked to delete."

DEFAULT_PATH = "/output/entry.txt"
MAX_CHARS = 280

def check(line):
    """Raise unless the text is one short, single-line sentence."""
    assert line and line == line.strip(), "empty or padded line"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert 1 <= len(line) <= MAX_CHARS, "must be 1-280 characters"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    line.encode("utf-8")  # raises if the text is not valid UTF-8

def main(argv):
    """Validate the line, then write it with no trailing newline."""
    check(DIARY_LINE)
    path = argv[1] if len(argv) > 1 else DEFAULT_PATH
    # No trailing newline: the file must hold exactly the sentence.
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(DIARY_LINE)
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
