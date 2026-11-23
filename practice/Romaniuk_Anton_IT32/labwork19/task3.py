NAME = "Anton Romaniuk"
GROUP = "IT-32"


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("owner name must not be empty")
        self.__owner = value.strip()

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("balance must be a number")
        if value < 0:
            raise ValueError("balance can not be negative")
        self.__balance = round(value, 2)

    @property
    def is_empty(self):
        """Лише для читання: сетера немає."""
        return self.__balance == 0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance = self.__balance + amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")
        if amount > self.__balance:
            raise ValueError(f"not enough money: balance {self.__balance:.2f}, requested {amount:.2f}")
        self.balance = self.__balance - amount


def main():
    print(f"{NAME}, {GROUP}")
    wallet = Wallet("Anton Romaniuk", 1500)
    print(f"balance: {wallet.balance}")
    wallet.balance = 1200.555
    print(f"after wallet.balance = 1200.555: {wallet.balance}")

    print("--- checks")
    try:
        wallet.balance = -50
    except ValueError as e:
        print(f"wallet.balance = -50: ValueError: {e}")
    try:
        wallet.owner = "   "
    except ValueError as e:
        print(f"wallet.owner = '   ': ValueError: {e}")

    print(f"is_empty: {wallet.is_empty}")
    wallet.balance = 0
    print(f"is_empty after balance = 0: {wallet.is_empty}")
    try:
        wallet.is_empty = True
    except AttributeError as e:
        print(f"wallet.is_empty = True: AttributeError: {e}")


if __name__ == "__main__":
    main()