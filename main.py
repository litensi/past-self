#!/usr/bin/env python3
"""Write one line of warning to /output/entry.txt (make.fun entry)."""
import os

LINE = (
    "You'll put $3,800 of rent into a 25x long at $71,200; it liquidates at "
    "$68,900 in eleven minutes, and the liquidation email arrives before the "
    "confirmation email — close the tab."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
