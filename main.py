#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original office-life joke to /output/entry.txt: the boss
who calls the open-plan office "collaborative" because the honest
description would not fit on the slide.
"""

import os

LINE = "My boss calls our open-plan office 'collaborative' because 'forty adults pretending not to hear each other chew' wouldn't fit on the slide."


def main():
    line = LINE.strip()
    assert line.endswith(".") and line.count(".") == 1, "entry must be exactly one sentence"
    assert 1 <= len(line) + 1 <= 199, "entry must fit the 1-199 char gate with its newline"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
