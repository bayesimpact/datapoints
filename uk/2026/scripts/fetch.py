"""Download the official files behind the tables, one at a time, into `sources/` (not kept in Git).

Run from the root with `uv run python uk/2026/scripts/fetch.py`. A file already there is left alone.
The ombudsman's robots.txt keeps programs out of its attachments, and NHS England's website turns them away: those three files are downloaded by hand.
"""

import csv
import time
from pathlib import Path
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
SOURCES = HERE.parent / "sources"
AGENT = {"User-Agent": "Mozilla/5.0 (compatible; datapoints)"}


def main() -> None:
    SOURCES.mkdir(exist_ok=True)
    with (HERE / "files.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            target = SOURCES / row["file"]
            if target.exists():
                continue
            if row["by_hand"]:
                print(f"{row['file']}: download it by hand from {row['address']}")
                continue
            with urlopen(Request(row["address"], headers=AGENT), timeout=60) as answer:
                target.write_bytes(answer.read())
            print(f"{row['file']}: {target.stat().st_size:,} bytes")
            time.sleep(3)


if __name__ == "__main__":
    main()
