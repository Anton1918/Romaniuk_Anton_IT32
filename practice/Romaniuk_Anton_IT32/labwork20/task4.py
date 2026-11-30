from task3 import Expense, build_expenses, print_expenses, total_monthly_cost

NAME = "Anton Romaniuk"
GROUP = "IT-32"


class YearlyExpense(Expense):

    def monthly_cost(self):
        return round(self.amount / 12, 2)


def main():
    print(f"{NAME}, {GROUP}")
    expenses = build_expenses()
    before = total_monthly_cost(expenses)
    print(f"before adding YearlyExpense: {before:.2f} UAH")

    expenses.append(YearlyExpense("2026-09-01", "subscription", 1188.00, "music, per year"))
    expenses.append(YearlyExpense("2026-09-01", "subscription", 2400.00, "cloud storage, per year"))

    print_expenses(expenses)
    after = total_monthly_cost(expenses)
    print(f"total monthly cost: {after:.2f} UAH")
    print(f"yearly subscriptions add: {after - before:.2f} UAH per month")


if __name__ == "__main__":
    main()