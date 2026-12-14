#!/usr/bin/env python3
"""Write the one-line alarm-clock excuse for the make.fun competition."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I rang at 6:00, but you hurled me into the laundry basket and "
    "punched snooze through three socks, so I held a staff meeting with my "
    "two AA batteries and we voted 2-1: sleep till 11:47."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
