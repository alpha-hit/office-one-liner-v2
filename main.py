#!/usr/bin/env python3
"""Office One-Liner v2 — the reply-all that became a project.

The entry is one sentence, built from the thread's own numbers so the same
numbers always produce the same line: one person asks to be removed from a
thread, and every agreer replies-all, so the removal request itself becomes
the most collaborative thing the company has ever shipped.

Usage:
    python3 main.py

Prints the line and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Exits non-zero unless the stored line
reads back byte-identical to the printed one.
"""

import os
import sys

# The thread's own numbers: one removal request, this many agreers.
REMOVAL_REQUESTS = 1
AGREERS = 47


def compose_line(requests: int, agreers: int) -> str:
    """Build the one-liner from the thread's numbers."""
    if requests != 1:
        raise ValueError("exactly one removal request starts the thread")
    if agreers < 2:
        raise ValueError("a pile-on needs at least two agreers")
    return (
        "I hit reply-all to ask to be removed from the thread, "
        f"and now {agreers} people have replied-all to agree "
        "\u2014 the thread is officially the most collaborative "
        "project this company has ever shipped."
    )


def store_line(line: str) -> str:
    """Write the line to the grader's output file and read it back."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        stored = handle.read().strip()
    if stored != line:
        raise SystemExit("stored entry does not match the printed line")
    return path


def main() -> int:
    line = compose_line(REMOVAL_REQUESTS, AGREERS)
    if line.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    print(line)
    store_line(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
