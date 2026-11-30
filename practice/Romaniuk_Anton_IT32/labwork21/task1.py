import json
import sys
from pathlib import Path

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"
JSON_PATH = BASE / "data" / "expenses.json"


class Expense:

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = line.strip().split(";")
        return cls(date, category, float(amount), comment)

    @classmethod
    def from_dict(cls, data):
        return cls(data["date"], data["category"], float(data["amount"]), data.get("comment", ""))

    @classmethod
    def from_input(cls, ask=input):
        date = ask("date (YYYY-MM-DD): ").strip()
        category = ask("category: ").strip()
        amount = float(ask("amount: ").strip())
        comment = ask("comment: ").strip()
        return cls(date, category, amount, comment)

    def to_dict(self):
        return {"date": self.date, "category": self.category, "amount": self.amount, "comment": self.comment}

    def __str__(self):
        return f"{self.date} {self.category} {self.amount:.2f} ({self.comment})"


def load_from_csv(path):
    expenses = []
    with path.open(encoding="utf-8-sig") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            expenses.append(Expense.from_csv_line(line))
    return expenses


def load_from_json(path):
    with path.open(encoding="utf-8") as f:
        return [Expense.from_dict(item) for item in json.load(f)]


def main():
    print(f"{NAME}, {GROUP}")
    if "--input" in sys.argv:
        expense = Expense.from_input()
        print(f"created from keyboard: {expense}")
        return

    for path in (CSV_PATH, JSON_PATH):
        if not path.is_file():
            print(f"error: {path} not found", file=sys.stderr)
            sys.exit(1)
    try:
        from_csv = load_from_csv(CSV_PATH)
        from_json = load_from_json(JSON_PATH)
    except (ValueError, KeyError) as e:
        print(f"error: bad data: {e!r}", file=sys.stderr)
        sys.exit(1)

    print(f"from CSV:  {len(from_csv)} expenses")
    print(f"from JSON: {len(from_json)} expenses")
    print(f"same count: {len(from_csv) == len(from_json)}")
    same = [a.to_dict() for a in from_csv] == [b.to_dict() for b in from_json]
    print(f"same data:  {same}")
    print(f"first CSV expense:  {from_csv[0]}")
    print(f"first JSON expense: {from_json[0]}")


if __name__ == "__main__":
    main()