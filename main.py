#!/usr/bin/env python3
"""Entry for the make.fun bounty "Gold or Bitcoin: One Line, One Year Out"
(u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223).

Writes the entry line to entry.txt in the output directory
(/output, or $MAKEFUN_OUTPUT_DIR when set). The line is plain UTF-8
text, well inside the gate's 1-140 character limit.
"""

import os
import sys

LINE = (
    "Bitcoin: supply capped at 21M, auditable by anyone; gold adds "
    "~1.5% yearly. Volatile, yes \u2014 but provable scarcity beats "
    "scarcity on trust."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
