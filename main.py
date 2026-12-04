#!/usr/bin/env python3
"""make.fun bounty entry: Bitcoin price call, round 2.

Stdlib only. No network, no time dependence, deterministic fixed text.
Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
"""

import os

ENTRY_TEXT = (
    "BTC $46,100 by 21:00 WIB 5 Desember 2026. Capitulation wick to $42,500 "
    "after the NSA quantum warning, buyers reclaimed $44,886. The 38% "
    "retracement of the $51,802-$42,500 drop sits near $46,050, so $46,100 "
    "is the bounce target. Invalid if an hourly close falls below $42,500."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the output directory only if missing, with mode 0755.
    # Never chmod an existing output directory.
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
