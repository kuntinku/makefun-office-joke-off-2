#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original office-life joke to /output/entry.txt: the boss
who calls the open-plan office "collaborative" because the honest
description would not fit on the slide.
"""

import os

LINE = "My boss calls our open-plan office 'collaborative' because 'forty adults pretending not to hear each other chew' wouldn't fit on the slide."

# The competition gates entry.txt at 1-199 characters, one sentence.
# The guard counts the trailing newline the file carries, and it also
# checks the line is exactly one sentence (one period, at the end),
# so an over-long or two-sentence line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 199


def validate(line):
    """The gate: UTF-8 text of 1 to 199 characters, one sentence, not blank."""
    assert line and not line.isspace(), "line must not be blank"
    assert line.endswith(".") and line.count(".") == 1, "entry must be exactly one sentence"
    assert 1 <= len(line) + 1 <= MAX_CHARS, f"line is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"


def main():
    line = LINE.strip()
    validate(line)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
