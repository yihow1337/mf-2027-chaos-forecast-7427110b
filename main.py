#!/usr/bin/env python3
"""Write this entry's 2027 chaos forecast to the competition output directory.

The forecast lives in entry.txt beside this file. It is written to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt, as the bare
line with no trailing newline, so the gate counts exactly the characters of
the forecast and nothing else. No clock, no randomness, no network: every run
produces the same bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 140


def forecast():
    """Return the single forecast line, free of surrounding whitespace."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        return fh.read().strip()


def main():
    line = forecast()
    if not line or len(line) > MAX_CHARS:
        print("entry.txt must be 1 to %d characters" % MAX_CHARS, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)

    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
