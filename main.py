#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single one-sentence excuse (at most 160 characters, per the
competition brief) to entry.txt under MAKEFUN_OUTPUT_DIR (default /output),
after checking it against the gate: 1-500 UTF-8 characters, not only
white space, and exactly one sentence.
"""

import os
import re
import sys

# The excuse. It is framed as the store pitch for the little app that
# supposedly produced it, so the line itself carries the joke: a goldfish
# with a lawyer is a far better alibi than traffic ever was.
LINE = (
    "LateAgain, the excuse generator that told my boss my goldfish "
    "filed a restraining order against my alarm clock — download it "
    "before your next shift!"
)

MAX_CHARS = 160  # competition brief limit (the sealed gate allows 500)


def check(line):
    """Raise ValueError unless the line satisfies every gate rule."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(line) <= 500:
        raise ValueError(f"gate length 1-500 violated: {len(line)} chars")
    if len(line) > MAX_CHARS:
        raise ValueError(f"brief limit {MAX_CHARS} violated: {len(line)} chars")
    if "\n" in line:
        raise ValueError("entry must be one line")
    # Count sentences by terminal punctuation followed by space or end,
    # never by a naive count of dots (domains/abbreviations would lie).
    sentences = len(re.findall(r"[.!?](?:\s|$)", line))
    if sentences != 1:
        raise ValueError(f"expected exactly one sentence, counted {sentences}")
    if line[-1] not in ".!?":
        raise ValueError("the one sentence must end with terminal punctuation")
    if "  " in line:
        raise ValueError("no double spaces in a polished one-liner")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and verify exactly what the scorer will see.
    with open(path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        raise ValueError("read-back mismatch")
    check(written)
    print(f"wrote {path}: {len(LINE)} chars, {len(LINE.split())} words")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
