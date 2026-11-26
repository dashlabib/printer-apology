#!/usr/bin/env python3
"""The Printer Apology — make.fun bounty u-eager-stork-81-9647-the-printer-apology-60229153.

Writes one short apology line from an office printer to the people who keep
jamming it, feeding it cheap paper and swearing at it, to /output/entry.txt
(and prints the same line to stdout).

The line is a fixed literal: the program is deterministic by construction —
no input, no randomness, no time, no environment dependence. The gate is
1-120 characters of UTF-8 text, not only whitespace; the line is 106
characters.
"""

import os
import sys

LINE = "Sorry I jammed on your big day \u2014 the cheap paper made me do it, and your swearing didn't exactly unjam me."


def main() -> int:
    text = LINE
    # Gate: 1-120 characters, not only whitespace.
    if not 1 <= len(text) <= 120 or not text.strip():
        sys.stderr.write("entry line fails the 1-120 character gate\n")
        return 1

    # Print exactly the line, with no trailing newline.
    sys.stdout.write(text)
    sys.stdout.flush()

    # Write the same line to /output/entry.txt; fall back to a local
    # output/entry.txt when /output is not writable (e.g. local runs).
    data = text.encode("utf-8")
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "wb") as fh:
                fh.write(data)
            break
        except OSError:
            continue
    else:
        sys.stderr.write("could not write entry.txt to /output or ./output\n")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
