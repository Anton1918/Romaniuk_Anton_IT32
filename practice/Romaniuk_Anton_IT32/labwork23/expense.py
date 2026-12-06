import math
import sys
from datetime import datetime
from pathlib import Path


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
        return math.isfinite(number) and number >= 0

    @classmethod
    def from_csv_line(cls, line):
        parts = [p.strip() for p in line.strip().split(";")]
        if len(parts) != 4:
            raise ValueError("expected 4 fields")
        date, category, amount, comment = parts
        if not cls.is_valid_date(date):
            raise ValueError(f"bad date {date!r}")
        if not cls.is_valid_amount(amount):
            raise ValueError(f"bad amount {amount!r}")
        return cls(date, category, float(amount), comment)

    def to_dict(self):
        return {"date": self.date, "category": self.category, "amount": self.amount, "comment": self.comment}

    def __str__(self):
        return f"{self.date} {self.category} {self.amount:.2f} ({self.comment})"


def load_expenses(path):
    expenses = []
    with Path(path).open(encoding="utf-8-sig") as f:
        for n, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            try:
                expenses.append(Expense.from_csv_line(line))
            except ValueError as e:
                print(f"line {n}: skipped ({e})", file=sys.stderr)
    return expenses