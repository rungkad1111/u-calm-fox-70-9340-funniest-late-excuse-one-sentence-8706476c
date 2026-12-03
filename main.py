#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes one line: the funniest excuse for arriving late to a meeting.
Python 3.13 standard library only, no network access. Deterministic:
the entry text is a constant, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my smartwatch thought I fell, called an ambulance, "
    "and I spent twenty minutes convincing the paramedics that tripping over "
    "my own shoelace isn't a medical emergency."
)


def validate_entry(text: str) -> str:
    """Validate the entry against the platform gate before writing.

    Gate: 1-199 characters, not only whitespace, UTF-8 text.
    Raises ValueError with a clear message when the gate fails.
    """
    if not (1 <= len(text) <= 199):
        raise ValueError(
            f"entry length {len(text)} outside 1-199 gate"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return text


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        line = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"entry rejected: {exc}", file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read-back check: the written file must be exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("entry.txt does not match validated entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
