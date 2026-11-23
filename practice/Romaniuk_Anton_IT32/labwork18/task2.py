NAME = "Anton Romaniuk"
GROUP = "IT-32"


class Student:
    college = "FKTBP VNU"
    count = 0

    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year
        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"


def public_class_attrs(cls):
    return {k: v for k, v in cls.__dict__.items() if not k.startswith("__") and not callable(v)}


def main():
    print(f"{NAME}, {GROUP}")
    a = Student("Anton", "Romaniuk", "IT-32", 2008)
    b = Student("Yulia", "Kovalenko", "IT-31", 2007)
    c = Student("Petro", "Shevchenko", "IT-31", 2008)

    print("1) college via class and via object")
    print(f"   Student.college:  {Student.college}")
    print(f"   a.college:        {a.college}")

    print("2) change college on one object only: b.college = 'Another College'")
    b.college = "Another College"
    print(f"   a.college:        {a.college}")
    print(f"   b.college:        {b.college}")
    print(f"   c.college:        {c.college}")
    print(f"   Student.college:  {Student.college}")

    print("3) count of created students")
    print(f"   Student.count:    {Student.count}")

    print("4) where each attribute is stored")
    print(f"   a.__dict__:       {a.__dict__}")
    print(f"   b.__dict__:       {b.__dict__}")
    print(f"   Student.__dict__ (data only): {public_class_attrs(Student)}")


if __name__ == "__main__":
    main()