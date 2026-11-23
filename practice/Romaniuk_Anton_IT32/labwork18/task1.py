NAME = "Anton Romaniuk"
GROUP = "IT-32"
YEAR = 2026


class Student:

    def __init__(self, name, surname, group, birth_year):
        if not name or not surname:
            raise ValueError("name and surname must not be empty")
        if not isinstance(birth_year, int) or birth_year < 1900:
            raise ValueError(f"bad birth year: {birth_year!r}")
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        if year < self.birth_year:
            raise ValueError("year is earlier than the birth year")
        return year - self.birth_year

    def card(self):
        lines = [self.full_name(), f"group: {self.group}", f"age in {YEAR}: {self.age(YEAR)}"]
        width = max(len(line) for line in lines) + 2
        border = "+" + "-" * (width + 1) + "+"
        rows = [f"| {line.ljust(width)}|" for line in lines]
        return "\n".join([border, *rows, border])


def main():
    print(f"{NAME}, {GROUP}")
    me = Student("Anton", "Romaniuk", "IT-32", 2008)
    mate = Student("Yulia", "Kovalenko", "IT-31", 2007)
    print(me.card())
    print(mate.card())


if __name__ == "__main__":
    main()