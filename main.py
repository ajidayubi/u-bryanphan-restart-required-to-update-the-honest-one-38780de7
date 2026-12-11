#!/usr/bin/env python3
"""Restart Required to Update - honest one-line popup entry.

Writes the single popup line to <output>/entry.txt and enforces the
competition gate: UTF-8 text, 1-199 characters, deterministic output.

The line is a fixed, hand-written string: no randomness, no time,
no environment input, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "Restart required to install updates. We waited for 40 unsaved tabs, "
    "an unsaved invoice, and your 2:47 a.m. draft \u2014 then picked now. "
    "This patch only moves an icon. [Restart] [Lie to me later]"
)

MIN_CHARS = 1
MAX_CHARS = 199


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            "gate FAIL: entry is %d chars, need %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(out, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            print("verify FAIL: entry.txt does not match ENTRY", file=sys.stderr)
            return 1
    print(
        "wrote %s (%d chars, %d bytes)"
        % (out, len(text), len(text.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
