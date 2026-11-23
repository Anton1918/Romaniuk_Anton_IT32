import sys
from pathlib import Path

from task3 import Wallet

NAME = "Anton Romaniuk"
GROUP = "IT-32"
BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "data" / "expenses.csv"
BUDGET = 10000.0


def read_expenses(path):
    """Список (date, category, amount, comment); заголовок, коментарі та порожні рядки пропускаються."""
    result = []
    with path.open(encoding="utf-8-sig") as f:
        for n, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#") or line.lower().startswith("date;"):
                continue
            parts = [p.strip() for p in line.split(";")]
            try:
                d, category, amount = parts[0], parts[1], float(parts[2])
                comment = parts[3] if len(parts) > 3 else ""
            except (IndexError, ValueError):
                print(f"line {n}: skipped (bad row)", file=sys.stderr)
                continue
            y, m, day = d.split("-") if d.count("-") == 2 else ("", "", d)
            result.append((f"{day}.{m}.{y}" if y else d, category, amount, comment))
    return result


def main():
    print(f"{NAME}, {GROUP}")
    budget = BUDGET
    if len(sys.argv) > 2:
        print("usage: python task4.py [budget]", file=sys.stderr)
        sys.exit(2)
    if len(sys.argv) == 2:
        try:
            budget = float(sys.argv[1])
        except ValueError:
            print("usage: python task4.py [budget]", file=sys.stderr)
            sys.exit(2)
        if budget < 0:
            print("error: budget can not be negative", file=sys.stderr)
            sys.exit(1)

    if not CSV_PATH.is_file():
        print(f"error: {CSV_PATH} not found", file=sys.stderr)
        sys.exit(1)

    expenses = read_expenses(CSV_PATH)
    wallet = Wallet("Anton Romaniuk", budget)
    print(f"budget: {wallet.balance:.2f} UAH")

    spent = 0.0
    done = 0
    for date_text, category, amount, comment in expenses:
        try:
            wallet.withdraw(amount)
        except ValueError:
            missing = amount - wallet.balance
            print(f"stopped: not enough money for expense #{done + 1}: "
                  f"{date_text} {category} {amount:.2f} ({comment})")
            print(f"missing: {missing:.2f} UAH")
            break
        spent += amount
        done += 1

    print(f"processed: {done} of {len(expenses)} expenses")
    print(f"spent: {spent:.2f} UAH")
    print(f"left: {wallet.balance:.2f} UAH")


if __name__ == "__main__":
    main()