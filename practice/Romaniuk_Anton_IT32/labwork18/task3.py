import math
import sys
from datetime import date
from pathlib import Path

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"
LIMIT = 700.0


class Expense:

    def __init__(self, date_, category, amount, comment=""):
        if isinstance(date_, str):
            date_ = date.fromisoformat(date_)
        amount = float(amount)
        if not math.isfinite(amount) or amount < 0:
            raise ValueError(f"bad amount: {amount!r}")
        self.date = date_
        self.category = category
        self.amount = amount
        self.comment = comment

    def is_big(self, limit):
        return self.amount > limit

    def describe(self):
        text = f"{self.date:%d.%m.%Y} {self.category} {self.amount:.2f}"
        return f"{text} ({self.comment})" if self.comment else text


def load_expenses(path):
    expenses = []
    with Path(path).open(encoding="utf-8-sig") as f:
        for n, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            parts = [p.strip() for p in line.split(";")]
            if len(parts) not in (3, 4):
                print(f"line {n}: skipped (expected 4 fields)", file=sys.stderr)
                continue
            try:
                expenses.append(Expense(parts[0], parts[1], parts[2], parts[3] if len(parts) == 4 else ""))
            except ValueError as e:
                print(f"line {n}: skipped ({e})", file=sys.stderr)
    return expenses


def main():
    print(f"{NAME}, {GROUP}")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    expenses = load_expenses(CSV_PATH)
    print(f"records: {len(expenses)}")
    print(f"big expenses (amount > {LIMIT:.2f}):")
    big = [e for e in expenses if e.is_big(LIMIT)]
    for e in big:
        print(f"  {e.describe()}")
    print(f"big count: {len(big)}")


if __name__ == "__main__":
    main()