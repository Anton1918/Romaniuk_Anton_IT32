import math
import sys

from task3 import CSV_PATH, Expense, load_expenses

NAME = "Anton Romaniuk"
GROUP = "IT-32"


class ExpenseBook:

    def __init__(self):
        self.expenses = []

    def __len__(self):
        return len(self.expenses)

    def add(self, expense):
        if not isinstance(expense, Expense):
            raise TypeError("expense must be an Expense object")
        self.expenses.append(expense)

    def total(self):
        return math.fsum(e.amount for e in self.expenses)

    def by_category(self, category):
        return [e for e in self.expenses if e.category == category]

    def category_totals(self):
        result = {}
        for e in self.expenses:
            result.setdefault(e.category, []).append(e.amount)
        return {cat: math.fsum(values) for cat, values in result.items()}

    def top(self, n):
        return sorted(self.expenses, key=lambda e: e.amount, reverse=True)[:max(n, 0)]


def main():
    print(f"{NAME}, {GROUP}")
    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)

    book = ExpenseBook()
    for expense in load_expenses(CSV_PATH):
        book.add(expense)

    print(f"records: {len(book)}")
    print(f"total: {book.total():.2f} UAH")

    print("by category:")
    for category, total in book.category_totals().items():
        print(f"  {category:<12}{total:>9.2f}")

    category = "electronics"
    print(f"by_category({category!r}):")
    for e in book.by_category(category):
        print(f"  {e.describe()}")

    print("top 3:")
    for e in book.top(3):
        print(f"  {e.describe()}")


if __name__ == "__main__":
    main()