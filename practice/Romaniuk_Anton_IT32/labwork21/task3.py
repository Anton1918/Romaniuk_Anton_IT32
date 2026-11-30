import re
import sys
from pathlib import Path

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"


class Expense:
    currency = "UAH"   # змінна КЛАСУ: спільна для всіх витрат
    count = 0          # лічильник створених об'єктів

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
        Expense.count += 1     # саме через клас, щоб лічильник був спільний

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = (p.strip() for p in line.strip().split(";"))
        return cls(date, category, float(amount), comment)

    @classmethod
    def set_currency(cls, code):
        if not re.fullmatch(r"[A-Z]{3}", code):
            raise ValueError(f"bad currency code {code!r}: expected three capital letters, e.g. 'USD'")
        cls.currency = code

    def __str__(self):
        return f"{self.date} {self.category} {self.amount:.2f} {self.currency} ({self.comment})"


def load_expenses(path):
    expenses = []
    with path.open(encoding="utf-8-sig") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            expenses.append(Expense.from_csv_line(line))
    return expenses


def show(expenses, n=3):
    for e in expenses[:n]:
        print(f"  {e}")


def main():
    print(f"{NAME}, {GROUP}")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    try:
        expenses = load_expenses(CSV_PATH)
    except ValueError as e:
        print(f"error: bad data: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"created expenses: {len(expenses)} (Expense.count = {Expense.count})")
    print(f"currency: {Expense.currency}")
    show(expenses)

    print('Expense.set_currency("USD")')
    Expense.set_currency("USD")
    print(f"currency: {Expense.currency}")
    show(expenses)
    print(f"all {len(expenses)} objects use the new currency: {all(e.currency == 'USD' for e in expenses)}")

    try:
        Expense.set_currency("us")
    except ValueError as e:
        print(f"Expense.set_currency('us'): ValueError: {e}")


if __name__ == "__main__":
    main()