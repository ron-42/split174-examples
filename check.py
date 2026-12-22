"""Checks that every example adds up. Run: python3 check.py"""

import csv
import json
import re
import sys
from decimal import Decimal
from pathlib import Path


def number(text: str) -> Decimal:
    return Decimal(text.replace(",", "") or 0)


def mistakes(folder: Path) -> list[str]:
    details = json.loads((folder / "details.json").read_text())
    lines = list(csv.DictReader((folder / "invoice.csv").open()))
    entries = list(csv.DictReader((folder / "timelog.csv").open()))
    found = []
    for line in lines:
        if line["hours"] and number(line["hours"]) * number(line["rate"]) != number(line["amount"]):
            found.append(f"{line['description']}: hours x rate isn't the amount")
    billed = sum(max(number(line["hours"]), 0) for line in lines)
    logged = sum(number(entry["hours"]) for entry in entries)
    if billed != logged:
        found.append(f"{logged} hours logged, {billed} billed")
    if "(made up)" not in details["client"]:
        found.append("the client must say it is made up")
    if not any(re.match(r"#\d+", entry["refs"]) for entry in entries):
        found.append("no pull requests in the time log")
    if not (folder / "invoice.pdf").read_bytes().startswith(b"%PDF"):
        found.append("invoice.pdf isn't a PDF")
    return found


def main() -> None:
    bad = 0
    for folder in sorted(Path(__file__).parent.glob("[0-9]-*")):
        problems = mistakes(folder)
        bad += bool(problems)
        print(folder.name, "OK" if not problems else "; ".join(problems))
    sys.exit(bad)


if __name__ == "__main__":
    main()
