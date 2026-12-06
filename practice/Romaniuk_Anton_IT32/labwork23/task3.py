import sys
from pathlib import Path

from exporters import Exporter, HtmlExporter
from expense import load_expenses

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"


class IncompleteHtmlExporter(Exporter):

    def extension(self):
        return "html"


def main():
    print(f"{NAME}, {GROUP}")

    print("1) HtmlExporter with extension() only:")
    try:
        IncompleteHtmlExporter()
    except TypeError as error:
        print("error:", error)

    print("2) HtmlExporter with export() added:")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    expenses = load_expenses(CSV_PATH)
    exporter = HtmlExporter()
    path = exporter.target(BASE / "report")
    exporter.export(expenses, path)
    print(f"saved: {path.name} ({len(expenses)} records)")
    print("open it in a browser to see the table")


if __name__ == "__main__":
    main()