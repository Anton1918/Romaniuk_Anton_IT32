class Person:

    def __init__(self, name, surname):
        if not name.strip() or not surname.strip():
            raise ValueError("name and surname must not be empty")
        self.name = name.strip()
        self.surname = surname.strip()

    def describe(self):
        return f"{self.name} {self.surname}"


class Student(Person):

    def __init__(self, name, surname, group):
        super().__init__(name, surname)
        self.group = group

    def describe(self):
        return f"{super().describe()}, {self.group}"


class GroupLeader(Student):

    def __init__(self, name, surname, group, phone):
        super().__init__(name, surname, group)
        self.phone = phone

    def describe(self):
        return f"{super().describe()}, group leader, {self.phone}"


def main():
    me = Student("Anton", "Romaniuk", "IT-32")
    leader = GroupLeader("Bohdana", "Tsykhovych", "IT-32", "+380 99 245 48 55")
    print(me.describe())
    print(leader.describe())


if __name__ == "__main__":
    main()