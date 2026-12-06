from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

NAME = "Anton Romaniuk"
GROUP = "IT-32"

ONE = Decimal(1)


class Money:

    def __init__(self, amount, currency="UAH"):
        if isinstance(amount, bool):
            raise TypeError("amount must be a number or a numeric string")
        try:
            value = Decimal(str(amount))
        except InvalidOperation:
            raise ValueError(f"bad amount: {amount!r}") from None
        if not value.is_finite():
            raise ValueError(f"bad amount: {amount!r}")
        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("currency must be a non-empty string")
        self.cents = int((value * 100).quantize(ONE, rounding=ROUND_HALF_UP))
        self.currency = currency.strip()

    @classmethod
    def from_cents(cls, cents, currency="UAH"):
        return cls(Decimal(cents) / 100, currency)

    def _check_same_currency(self, other):
        if self.currency != other.currency:
            raise ValueError("different currencies")

    # --- арифметика ---
    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_same_currency(other)
        return Money.from_cents(self.cents + other.cents, self.currency)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_same_currency(other)
        return Money.from_cents(self.cents - other.cents, self.currency)

    def __mul__(self, factor):
        if isinstance(factor, bool) or not isinstance(factor, (int, float, Decimal)):
            return NotImplemented
        cents = (Decimal(self.cents) * Decimal(str(factor))).quantize(ONE, rounding=ROUND_HALF_UP)
        return Money.from_cents(int(cents), self.currency)

    __rmul__ = __mul__

    # --- порівняння ---
    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.cents == other.cents and self.currency == other.currency

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_same_currency(other)
        return self.cents < other.cents

    def __hash__(self):
        return hash((self.cents, self.currency))

    # --- подання ---
    def _amount_text(self):
        sign = "-" if self.cents < 0 else ""
        whole, frac = divmod(abs(self.cents), 100)
        return f"{sign}{whole}.{frac:02d}"

    def __str__(self):
        return f"{self._amount_text()} {self.currency}"

    def __repr__(self):
        return f"Money('{self._amount_text()}', {self.currency!r})"


def main():
    print(f"{NAME}, {GROUP}")

    print("float:  0.1 + 0.2 == 0.3 ->", 0.1 + 0.2 == 0.3)
    print("Money:  Money(0.1) + Money(0.2) == Money(0.3) ->", Money(0.1) + Money(0.2) == Money(0.3))
    print("print(Money(0.1) + Money(0.2)) ->", Money(0.1) + Money(0.2))

    try:
        Money(10, "UAH") + Money(10, "USD")
    except ValueError as e:
        print(f"UAH + USD: ValueError: {e}")

    print("sub:  ", Money(100) - Money(35.5))
    print("mul:  ", Money(85.5) * 3, "| rmul:", 2 * Money(19.99))
    print("repr: ", repr(Money(1290)))
    print("eq:   ", Money(5) == Money(5.00), "| different currency:", Money(5) == Money(5, "USD"))
    print("lt:   ", Money(5) < Money(7), "|", Money(7) < Money(5))


if __name__ == "__main__":
    main()