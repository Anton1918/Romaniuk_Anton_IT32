import math
from datetime import date

NAME = "Anton Romaniuk"
GROUP = "IT-32"


class Expense:

    def __init__(self, date_, category, amount, comment=""):
        if isinstance(date_, str):
            date_ = date.fromisoformat(date_)
        if not math.isfinite(amount) or amount < 0:
            raise ValueError(f"bad amount: {amount!r}")
        self.date = date_
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def monthly_cost(self):
        return round(self.amount, 2)


class RecurringExpense(Expense):

    def __init__(self, date_, category, amount, times_per_month, comment=""):
        super().__init__(date_, category, amount, comment)
        if times_per_month < 0:
            raise ValueError("times_per_month must not be negative")
        self.times_per_month = times_per_month

    def monthly_cost(self):
        return round(self.amount * self.times_per_month, 2)


class SharedExpense(Expense):

    def __init__(self, date_, category, amount, people, comment=""):
        super().__init__(date_, category, amount, comment)
        if people < 1:
            raise ValueError("people must be at least 1")
        self.people = people

    def monthly_cost(self):
        return round(self.amount / self.people, 2)


def build_expenses():
    return [
        Expense("2026-09-29", "electronics", 2450.00, "headphones"),
        Expense("2026-09-24", "books", 380.00, "programming notebook"),
        RecurringExpense("2026-09-01", "transport", 68.00, 40, "city bus, 2 rides per day"),
        RecurringExpense("2026-09-01", "cafe", 310.00, 4, "pancakes and tea, weekly"),
        SharedExpense("2026-09-01", "rent", 8000.00, 2, "apartment with a roommate"),
        SharedExpense("2026-09-01", "utilities", 1200.00, 3, "shared by three people"),
    ]


def total_monthly_cost(expenses):
    total = 0.0
    for expense in expenses:
        total += expense.monthly_cost()
    return round(total, 2)


def print_expenses(expenses):
    for e in expenses:
        print(f"{type(e).__name__:<17} {e.category:<12} {e.amount:>9.2f} -> {e.monthly_cost():>9.2f}  ({e.comment})")


def main():
    print(f"{NAME}, {GROUP}")
    expenses = build_expenses()
    print_expenses(expenses)
    print(f"total monthly cost: {total_monthly_cost(expenses):.2f} UAH")


if __name__ == "__main__":
    main()