import sys
from pathlib import Path

from task1 import Money

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"


class NaiveMoney(Money):

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError("different currencies")
        return NaiveMoney.from_cents(self.cents + other.cents, self.currency)


def load_money(path):
    items = []
    with path.open(encoding="utf-8-sig") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            parts = line.split(";")
            items.append(Money(parts[2].strip()))
    return items


def main():
    print(f"{NAME}, {GROUP}")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    try:
        items = load_money(CSV_PATH)
    except (ValueError, IndexError) as e:
        print(f"error: bad data: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"items: {len(items)} Money objects")
    ordered = sorted(items)
    print("sorted:", ", ".join(str(m) for m in ordered))
    print(f"smallest: {ordered[0]}, largest: {ordered[-1]}")

    try:
        sum(items)
    except TypeError as e:
        print(f"sum(items): TypeError: {e}")
    total = sum(items, Money(0))
    print(f"sum(items, Money(0)) = {total}")
    print(f"check (cents): {total.cents} cents = {sum(m.cents for m in items)} cents")

    try:
        NaiveMoney(10) + 5
    except AttributeError as e:
        print(f"Money(10) + 5 without NotImplemented: AttributeError: {e}")
    try:
        Money(10) + 5
    except TypeError as e:
        print(f"Money(10) + 5 with NotImplemented:    TypeError: {e}")


if __name__ == "__main__":
    main()