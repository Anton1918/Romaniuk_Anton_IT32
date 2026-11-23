NAME = "Anton Romaniuk"
GROUP = "IT-32"


class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("owner name must not be empty")
        if balance < 0:
            raise ValueError("balance can not be negative")
        self.owner = owner
        self.__balance = round(balance, 2)

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.__balance = round(self.__balance + amount, 2)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")
        if amount > self.__balance:
            raise ValueError(f"not enough money: balance {self.__balance:.2f}, requested {amount:.2f}")
        self.__balance = round(self.__balance - amount, 2)


def main():
    print(f"{NAME}, {GROUP}")
    wallet = Wallet("Anton Romaniuk", 1500)
    print(f"balance via method: {wallet.get_balance()}")
    wallet.deposit(500)
    print(f"deposit 500 -> {wallet.get_balance()}")
    wallet.withdraw(300)
    print(f"withdraw 300 -> {wallet.get_balance()}")
    try:
        wallet.withdraw(5000)
    except ValueError as e:
        print(f"withdraw 5000: ValueError: {e}")

    print("--- encapsulation")
    try:
        print(wallet.__balance)
    except AttributeError as e:
        print(f"wallet.__balance: AttributeError: {e}")
    print(f"wallet._Wallet__balance: {wallet._Wallet__balance}")   # name mangling
    print(f"wallet.__dict__: {wallet.__dict__}")


if __name__ == "__main__":
    main()