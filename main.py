#!/usr/bin/env python3
"""Write one excuse for forgetting an important meeting.

The line is a single English sentence an employee could actually say to
their boss: they delivered their update to the wrong meeting, the
strangers there applauded, and -- the punchline, saved for the end --
they stayed for questions instead of leaving to find the real meeting.
Pure standard library, no network, deterministic output.
"""

import os
import sys

ENTRY = (
    "I gave my update to the wrong meeting, and the strangers "
    "applauded, so I stayed for questions."
)

# Details that carry the joke; all must be present in the final line.
REQUIRED_DETAILS = ("wrong meeting", "strangers applauded", "stayed for questions")

MAX_CHARS = 150
MAX_WORDS = 20


def validate(text):
    """Raise ValueError unless text fits the gate and the brief."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces, no padding")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 150 characters: %d" % len(text))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry exceeds 20 words: %d" % len(words))
    if text[-1] not in ".!?":
        raise ValueError("entry must end as a complete sentence")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        raise ValueError("entry must be exactly one sentence")
    for detail in REQUIRED_DETAILS:
        if detail not in text:
            raise ValueError("entry is missing required detail: %r" % detail)
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    # Write via a sibling temp file, then rename, so a reader never
    # sees a half-written entry; the rename stays on the same mount.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, "/output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
