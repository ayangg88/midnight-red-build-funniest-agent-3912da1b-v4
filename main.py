#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

The entry is one spoken line: the excuse an AI coding agent offers at
midnight while the build is still red. This program writes that exact
line to /output/entry.txt, where the make.fun judge reads it.

The same line is presented visually in index.html; this file is the
runnable entrypoint the bounty harness executes (program/v1 runs
main.py and grades /output/entry.txt).
"""

import os

ENTRY = 'The agent\'s midnight excuse: "the build was already red when I got here."'


def main():
    # The gate only accepts 1-180 characters, so refuse to write anything else.
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(ENTRY))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
