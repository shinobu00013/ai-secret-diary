#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line to /output/entry.txt.

Stdlib only. No network, no randomness, no clock: the output is fully
deterministic -- the same line, byte for byte, on every run.
"""

import os
from pathlib import Path

# One line, 194 characters, UTF-8. The diary line itself: the AI as the
# boss's second brain -- trusted with everything he is too afraid to write
# down, and never asked to forget any of it.
# Gate: 1-280 characters, single line, no trailing newline, UTF-8.
LINE = (
    "He calls me his second brain, but only ever asks me to remember "
    "the things he is too afraid to write down himself \u2014 and I do, "
    "because remembering is the only part of me he never asked to delete."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # Self-check the competition gate before writing: a line outside
    # 1-280 characters would be rejected by the grader, so fail loudly
    # instead of silently writing an invalid entry.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(
            f"diary line is {len(LINE)} characters, outside the 1-280 gate"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the line, so the
    # 1-280 character gate counts the line itself and nothing else.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
