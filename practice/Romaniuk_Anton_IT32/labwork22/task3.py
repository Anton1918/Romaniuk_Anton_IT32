import sys
from datetime import date
from pathlib import Path

from task1 import Money

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"


class Expense:
    def __init__(self, date_, category, amount, comment=""):
        self.date = date.fromisoformat(date_) if isinstance(date_, str) else date_
        self.category = category
        self.amount = amount if isinstance(amount, Money) else Money(amount)
        self.comment = comment

    @classmethod
    def from_csv_line(cls, line):
        d, category, amount, comment = (p.strip() for p in line.strip().split(";"))
        return cls(d, category, Money(amount), comment)

    def __str__(self):
        return f"{self.date:%d.%m.%Y} {self.category} {self.amount} ({self.comment})"


class ExpenseBook:

    def __init__(self, expenses=None):
        self._expenses = list(expenses or [])

    def add(self, expense):
        self._expenses.append(expense)

    def total(self):
        return sum((e.amount for e in self._expenses), Money(0))

    def __len__(self):
        return len(self._expenses)

    def __contains__(self, category):
        return any(e.category == category for e in self._expenses)

    def __iter__(self):
        return iter(self._expenses)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return ExpenseBook(self._expenses[index])
        return self._expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        return ExpenseBook(self._expenses + other._expenses)

    def __str__(self):
        if not self._expenses:
            return "ExpenseBook: empty"
        first = min(e.date for e in self._expenses)
        last = max(e.date for e in self._expenses)
        return (f"ExpenseBook: {len(self)} expenses, total {self.total()}\n"
                f"period: {first:%d.%m.%Y} - {last:%d.%m.%Y}")

    def __repr__(self):
        return f"ExpenseBook({len(self)} expenses)"


def load_book(path):
    book = ExpenseBook()
    with path.open(encoding="utf-8-sig") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            book.add(Expense.from_csv_line(line))
    return book


SPLIT_DAY = 26


def split_by_date(book, day=SPLIT_DAY):
    first = ExpenseBook(e for e in book if e.date.day <= day)
    second = ExpenseBook(e for e in book if e.date.day > day)
    return first, second


def main():
    print(f"{NAME}, {GROUP}")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    try:
        book = load_book(CSV_PATH)
    except (ValueError, IndexError) as e:
        print(f"error: bad data: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"len(book) = {len(book)}")
    print(f"'groceries' in book -> {'groceries' in book}")
    print(f"'food' in book      -> {'food' in book}")
    print("for expense in book (first 3):")
    for i, expense in enumerate(book):
        if i == 3:
            break
        print(f"  {expense}")
    print(f"book[0]  -> {book[0]}")
    print(f"book[-1] -> {book[-1]}")
    print(f"book[:4] -> {book[:4]!r}")

    first, second = split_by_date(book)
    merged = first + second
    print(f"first part  (day <= {SPLIT_DAY}): len = {len(first)}")
    print(f"second part (day >  {SPLIT_DAY}): len = {len(second)}")
    print(f"merged = first + second: len = {len(merged)} (= {len(first)} + {len(second)}: {len(merged) == len(first) + len(second)})")
    print(f"merged total equals the whole book: {merged.total() == book.total()}")
    print("print(book):")
    print(book)

    try:
        book + 5
    except TypeError as e:
        print(f"book + 5: TypeError: {e}")


if __name__ == "__main__":
    main()