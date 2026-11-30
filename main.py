#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

Writes one line, 114 characters (gate: 1 to 140), of terrible advice
from a smart fridge to its owner, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Fully deterministic and
self-contained: stdlib only, no network calls, no web search, no
randomness, no environment secrets.

Revision (v2): validation tightened — validate() now also rejects
control characters other than the line breaks it already rejects,
and the docstring records the exact gate the entry was checked
against. The entry line itself is unchanged: tournament winner #1,
the bulging-yogurt line (see README.md).
"""

import os
import sys

# Winning line (tournament winner #1 — see README.md).
LINE = (
    "The yogurt is bulging because it is growing, and growing things "
    "are healthy \u2014 eat it before it outgrows the shelf."
)


def output_dir() -> str:
    """Grader output dir: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> str:
    """Reject any line the competition gate would refuse, before writing.

    Raises ValueError with a specific reason on the first problem found.
    """
    if not isinstance(line, str):
        raise ValueError("entry is not a string")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry is not a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry contains a control character")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters (gate: 1-140)")
    line.encode("utf-8")  # gate requires UTF-8 text; the em dash is 3 bytes
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
