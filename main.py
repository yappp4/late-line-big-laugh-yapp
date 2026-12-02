#!/usr/bin/env python3
"""Late Line, Big Laugh - one short line excusing a late arrival at work.

Writes a single short line of text to entry.txt inside the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os

LINE = "My train was delayed because a swan was on the track, and the swan had seniority."


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def main():
    line = LINE.strip()
    if not line or len(line) > 140:
        raise ValueError("entry line must be 1-140 characters")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
