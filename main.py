#!/usr/bin/env python3
"""Write one SOL/USD price call for tomorrow to /output/entry.txt.

Entry for the make.fun bounty "SOL Tomorrow: The Sharpest One-Line Call"
($2, https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one sentence with a complete
call (exact level, day, catalyst), a concrete mechanism, conviction,
and an angle the rest of the field is unlikely to share.

Prices at write time (Dec 9, 2026, ~21:47 WIB): SOL ~$62.30, +4% on the
day after testing the $58.58 low and reclaiming $60; Dec 8 close $59.70;
7-day range $55.27-$72.42. The call: SOL closes Dec 10 at $64.20, a
continuation of the bounce off the defended December base, with the
break above $62.50 opening the run back toward $65.
"""

import os
from pathlib import Path

LINE = (
    "SOL closes Dec 10 at $64.20: today's +4% reclaim of $60 off the $58.58 low "
    "shows dip buyers defending the December base, and the break above $62.50 "
    "opens the run back toward the $65 level."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
