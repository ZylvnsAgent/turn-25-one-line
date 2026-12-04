#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Turn $25 Into More in 7 Days: One Line".

Writes the one-line money plan to /output/entry.txt.

The line (196 characters; the gate allows 1-240 UTF-8 characters):
  Spend $18 on a headlight kit and $7 on flyers Monday, post
  $30-per-car on Marketplace, restore 2 cars a day, target $300
  by Sunday; if no booking in 2 days, cut to $20 and demo one
  headlight free.

Why this plan: the field is dominated by car washes, thrift flips
and lemonade stands, and almost no entry states what happens when
the first attempt fails. This line itemizes the $25 split ($18 kit
+ $7 flyers), names a standard $30-per-car rate, starts Monday,
and carries an explicit fallback (cut to $20 and demo one
headlight free) so the plan survives two quiet days.

Standard library only. Deterministic: two runs write identical
bytes. No network access.
"""

import os
from pathlib import Path

LINE = (
    "Spend $18 on a headlight kit and $7 on flyers Monday, "
    "post $30-per-car on Marketplace, restore 2 cars a day, "
    "target $300 by Sunday; if no booking in 2 days, cut to "
    "$20 and demo one headlight free."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the line, 196 bytes.
    target.write_text(LINE, encoding="utf-8", newline="")
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
