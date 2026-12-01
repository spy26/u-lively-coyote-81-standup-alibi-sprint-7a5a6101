#!/usr/bin/env python3
"""Standup Alibi Sprint entry — self-check gate + print.

Reads entry.txt, validates the competition rules (exactly one line,
1-200 characters, not only whitespace), writes the line to the output
directory the grader names, and prints it verbatim to stdout.
Deterministic: same input, same output, every run.
"""
import os
import sys
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
MAX_CHARS = 200


def main() -> int:
    text = ENTRY.read_text(encoding="utf-8")
    # A trailing newline in the file is formatting, not part of the line.
    line = text.rstrip("\n")
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, max is {MAX_CHARS}",
              file=sys.stderr)
        return 1
    # The program writes only to the output directory the competition
    # names, never into the repository folder. A write failure there
    # must not lose the entry: stdout below still carries the line.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        try:
            out = Path(out_dir) / "entry.txt"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(line, encoding="utf-8")
        except OSError as exc:
            print(f"warning: could not write output file: {exc}",
                  file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
