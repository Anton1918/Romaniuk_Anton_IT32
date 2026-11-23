import math

NAME = "Anton Romaniuk"
GROUP = "IT-32"


class Wallet:

    def __init__(self, owner, balance):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("owner name must not be empty")
        if isinstance(balance, bool) or not isinstance(balance, (int, float)) or not math.isfinite(balance):
            raise ValueError("balance must be a number")
        if balance < 0:
            raise ValueError("balance can not be negative")
        self.owner = owner.strip()
        self.balance = round(balance, 2)


def main():
    print(f"{NAME}, {GROUP}")

    wallet = Wallet("Anton Romaniuk", 10000.456)
    print(f"created: owner={wallet.owner}, balance={wallet.balance}")

    attempts = [
        ("empty owner name", ("", 500)),
        ("negative balance", ("Anton Romaniuk", -100)),
    ]
    for title, args in attempts:
        try:
            Wallet(*args)
            print(f"unexpected: wallet was created ({title})")
        except ValueError as e:
            print(f"error ({title}): {e}")


if __name__ == "__main__":
    main()