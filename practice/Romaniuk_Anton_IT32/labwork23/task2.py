import csv
import json
import re
import sys
from pathlib import Path

from exporters import CsvExporter, JsonExporter, TxtExporter
from expense import load_expenses

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"


def count_records(path):
    if path.suffix == ".csv":
        with path.open(encoding="utf-8", newline="") as f:
            return sum(1 for _ in csv.reader(f, delimiter=";")) - 1
    if path.suffix == ".json":
        return len(json.loads(path.read_text(encoding="utf-8")))
    return sum(1 for line in path.read_text(encoding="utf-8").splitlines()
               if re.match(r"\d{4}-\d{2}-\d{2}", line))


def main():
    print(f"{NAME}, {GROUP}")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    expenses = load_expenses(CSV_PATH)

    exporters = [CsvExporter(), JsonExporter(), TxtExporter()]
    paths = []
    for exporter in exporters:
        path = exporter.target(BASE / "report")
        exporter.export(expenses, path)
        paths.append(path)
        print(f"saved: {path.name} ({len(expenses)} records)")

    counts = [count_records(p) for p in paths]
    print(f"records in files: {counts} -> same: {len(set(counts)) == 1 and counts[0] == len(expenses)}")


if __name__ == "__main__":
    main()