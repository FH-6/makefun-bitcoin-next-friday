"""Write the Bitcoin Next Friday bounty entry."""

import os
from pathlib import Path


ENTRY = (
    "2026-12-18 BTC: $49,360 USD — Q4's $10B+ long-liquidation flush "
    "leaves fewer leveraged longs to fuel forced selling."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
