import sys
from pathlib import Path

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"


class Expense:
    kind = "expenses"

    def __init__(self, date, category, amount, comment=""):
        self.date, self.category, self.amount, self.comment = date, category, amount, comment

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = (p.strip() for p in line.strip().split(";"))
        return cls(date, category, float(amount), comment)

    def balance_change(self):
        return -self.amount


class Income:
    kind = "income"

    def __init__(self, date, source, amount):
        self.date, self.source, self.amount = date, source, amount

    def balance_change(self):
        return self.amount


class Transfer:
    kind = "transfers"

    def __init__(self, date, from_card, to_card, amount):
        self.date, self.from_card, self.to_card, self.amount = date, from_card, to_card, amount

    def balance_change(self):
        return 0.0


def load_expenses(path):
    result = []
    with path.open(encoding="utf-8-sig") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            result.append(Expense.from_csv_line(line))
    return result


def main():
    print(f"{NAME}, {GROUP}")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    try:
        items = load_expenses(CSV_PATH)
    except ValueError as e:
        print(f"error: bad data: {e}", file=sys.stderr)
        sys.exit(1)

    items += [
        Income("2026-09-25", "scholarship", 2500.00),
        Income("2026-09-28", "part-time job", 6500.00),
        Transfer("2026-09-24", "main card", "savings card", 1500.00),
        Transfer("2026-09-27", "savings card", "main card", 700.00),
    ]

    totals = {"income": 0.0, "expenses": 0.0, "transfers": 0.0}
    balance = 0.0
    for item in items:
        change = item.balance_change()
        totals[item.kind] += change
        balance += change

    print(f"items: {len(items)}")
    print(f"income:    {totals['income']:>10.2f}")
    print(f"expenses:  {totals['expenses']:>10.2f}")
    print(f"transfers: {totals['transfers']:>10.2f}")
    print(f"balance:   {balance:>10.2f}")


if __name__ == "__main__":
    main()