import sys
from datetime import datetime
from pathlib import Path

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment

    @staticmethod
    def is_valid_date(text):
        try:
            datetime.strptime(text, "%Y-%m-%d")
        except (ValueError, TypeError):
            return False
        return True

    @staticmethod
    def is_valid_amount(value):
        try:
            number = float(value)
        except (ValueError, TypeError):
            return False
        return number == number and number not in (float("inf"), float("-inf")) and number >= 0

    @classmethod
    def from_csv_line(cls, line):
        parts = line.strip().split(";")
        if len(parts) != 4:
            raise ValueError("expected 4 fields")
        date, category, amount, comment = (p.strip() for p in parts)
        if not cls.is_valid_date(date):
            raise ValueError(f"bad date {date!r}")
        if not cls.is_valid_amount(amount):
            raise ValueError(f"bad amount {amount!r}")
        return cls(date, category, float(amount), comment)

    def __str__(self):
        return f"{self.date} {self.category} {self.amount:.2f} ({self.comment})"


def load_lines(lines, source="input"):
    expenses = []
    for n, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith("#") or line.lower().startswith("date;"):
            continue
        try:
            expenses.append(Expense.from_csv_line(line))
        except ValueError as e:
            print(f"{source}, line {n}: skipped ({e})", file=sys.stderr)
    return expenses


def main():
    print(f"{NAME}, {GROUP}")

    print("static methods work without an object:")
    for text in ("2026-09-23", "2026-02-30", "23.09.2026", "abc"):
        print(f"  Expense.is_valid_date({text!r}) -> {Expense.is_valid_date(text)}")
    for value in ("85.50", "0", "abc", "-5", "nan"):
        print(f"  Expense.is_valid_amount({value!r}) -> {Expense.is_valid_amount(value)}")

    print("loading lines with mistakes (bad rows are skipped with a message):")
    sample = [
        "2026-09-21;food;85.50;lunch",
        "2026-02-30;food;10.00;date does not exist",
        "2026-09-22;food;abc;amount is not a number",
        "this is not a csv row",
        "2026-09-23;transport;40.00;bus",
    ]
    loaded = load_lines(sample, "sample")
    print(f"sample: {len(loaded)} of {len(sample)} rows loaded")

    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    with CSV_PATH.open(encoding="utf-8-sig") as f:
        real = load_lines(f, CSV_PATH.name)
    print(f"{CSV_PATH.name}: {len(real)} expenses loaded")


if __name__ == "__main__":
    main()