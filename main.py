#!/usr/bin/env python3
"""Write the entry line to the output directory.

The entry is one fixed plain-text line, 190 characters, stored in this
repository as a string: a brutally honest 'Restart Required to Install
Updates' popup that waited for the worst possible moment -- 40 unsaved
tabs, an unsaved invoice, a 2:47 a.m. draft -- and admits the patch only
moves an icon. This program writes it byte for byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt), with no trailing
newline, so two runs write exactly the same bytes. No network, no
randomness, no model calls.
"""
import os

LINE = (
    "Restart required to install updates. We waited for 40 unsaved tabs, "
    "an unsaved invoice, and your 2:47 a.m. draft \u2014 then picked now. "
    "This patch only moves an icon. [Restart] [Lie to me later]"
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Gate: the competition accepts 1-199 characters; refuse to emit an
    # over-long line rather than ship an entry the grader rejects.
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} chars"
    # A plain fixed-string write: no rendering, no randomness, so every
    # run writes exactly the bytes stored in the repository.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
