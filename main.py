#!/usr/bin/env python3
"""One-Line Language Roast — entry program.

Writes a single roast line (at most 160 characters) to /output/entry.txt.
Pure standard library; deterministic; no network, no input files, no
arguments. The line itself is fixed: the joke is the deliverable, and the
program's job is to emit it byte-identically on every run.
"""

import os
import sys

ENTRY = "Go's error handling is just `if err != nil` copy-pasted so many times your function reads like terms of service."

MAX_CHARS = 160


def validate(text):
    """Return an error string, or None when the line is a legal entry."""
    if not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS)
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    text = ENTRY.strip()
    error = validate(text)
    if error is not None:
        print("error: " + error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
