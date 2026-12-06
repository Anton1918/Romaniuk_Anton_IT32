import sys

from task1 import Money
from task3 import CSV_PATH, ExpenseBook, load_book

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BUDGET = Money(10000)


class BudgetBook(ExpenseBook):

    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() > budget 
    def __lt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() < budget


def main():
    print(f"{NAME}, {GROUP}")
    budget = BUDGET
    if len(sys.argv) > 2:
        print("usage: python task4.py [budget]", file=sys.stderr)
        sys.exit(2)
    if len(sys.argv) == 2:
        try:
            budget = Money(sys.argv[1])
        except ValueError:
            print("usage: python task4.py [budget]", file=sys.stderr)
            sys.exit(2)

    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)
    try:
        book = BudgetBook(load_book(CSV_PATH))
    except (ValueError, IndexError) as e:
        print(f"error: bad data: {e}", file=sys.stderr)
        sys.exit(1)

    total = book.total()
    print(f"total expenses: {total}")
    print(f"budget:         {budget}")
    print(f"book > budget:  {book > budget}")
    if book > budget:
        print(f"over budget by {total - budget}")
    else:
        print(f"within budget, left {budget - total}")

    print("--- more comparisons")
    print(f"book > Money(5000):  {book > Money(5000)}")
    print(f"book < Money(5000):  {book < Money(5000)}")
    print(f"Money(5000) < book:  {Money(5000) < book}   (Python calls book.__gt__)")
    try:
        book > Money(100, "USD")
    except ValueError as e:
        print(f"book > Money(100, 'USD'): ValueError: {e}")


if __name__ == "__main__":
    main()