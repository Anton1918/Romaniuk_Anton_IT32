from task1 import GroupLeader, Person, Student

NAME = "Anton Romaniuk"
GROUP = "IT-32"


def table(title, row_labels, col_labels, cell):
    width = max(len(r) for r in row_labels) + 2
    col_w = max(len(c) for c in col_labels) + 2
    print(title)
    print(" " * width + "".join(c.ljust(col_w) for c in col_labels))
    for r in row_labels:
        print(r.ljust(width) + "".join(str(cell(r, c)).ljust(col_w) for c in col_labels))
    print()


def main():
    print(f"{NAME}, {GROUP}")
    person = Person("Anton", "Romaniuk")
    student = Student("Anton", "Romaniuk", "IT-32")
    leader = GroupLeader("Bohdana", "Tsykhovych", "IT-32", "+380 99 245 48 55")

    objects = {"person": person, "student": student, "leader": leader}
    classes = {"Person": Person, "Student": Student, "GroupLeader": GroupLeader, "object": object}

    table("isinstance(object, class):", list(objects), list(classes),
          lambda r, c: isinstance(objects[r], classes[c]))

    sub = {k: v for k, v in classes.items() if k != "object"}
    table("issubclass(class, class):", list(sub), list(sub),
          lambda r, c: issubclass(sub[r], sub[c]))

    print("GroupLeader.__mro__:")
    print("  " + " -> ".join(cls.__name__ for cls in GroupLeader.__mro__))
    print("  " + str(GroupLeader.__mro__))
    print()
    owners = [cls.__name__ for cls in GroupLeader.__mro__ if "describe" in cls.__dict__]
    print(f"describe() is defined in (in MRO order): {', '.join(owners)}")
    print(f"first match used for leader.describe(): {owners[0]}")
    print(f"leader.describe() -> {leader.describe()}")


if __name__ == "__main__":
    main()