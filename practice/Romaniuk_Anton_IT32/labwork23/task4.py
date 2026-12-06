import sys
from pathlib import Path

from exporters import CsvExporter, HtmlExporter, JsonExporter, TxtExporter
from expense import load_expenses

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"

EXPORTERS = {
    "csv": CsvExporter(),
    "json": JsonExporter(),
    "txt": TxtExporter(),
    "html": HtmlExporter(),
}


def main():
    print(f"{NAME}, {GROUP}")
    if len(sys.argv) != 2:
        print(f"usage: python task4.py <format>   (formats: {', '.join(sorted(EXPORTERS))})", file=sys.stderr)
        sys.exit(2)

    fmt = sys.argv[1].lower().lstrip(".")
    exporter = EXPORTERS.get(fmt)
    if exporter is None:
        print(f"error: unknown format {fmt!r}. Available formats: {', '.join(sorted(EXPORTERS))}", file=sys.stderr)
        sys.exit(2)

    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    expenses = load_expenses(CSV_PATH)
    path = exporter.target(BASE / "report")
    try:
        exporter.export(expenses, path)
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"saved: {path.name} ({len(expenses)} records)")


if __name__ == "__main__":
    main()