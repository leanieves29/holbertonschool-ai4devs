#!/usr/bin/python3
"""Print the average grade of each student (fixed version of bug4.py)."""


def average(grades):
    """Return the average of a list of grades."""
    total = 0
    for grade in grades:
        total += grade
    return total / len(grades)


def describe(name, grades):
    """Return a line with the student's average, or 'no grades'."""
    if grades:
        return "{}: {:.2f}".format(name, average(grades))
    return "{}: no grades".format(name)


if __name__ == "__main__":
    students = {
        "Ana": [90, 80, 82],
        "Luis": [],
        "Marta": [70, 100],
    }
    for name, grades in students.items():
        print(describe(name, grades))

    assert describe("Ana", [90, 80, 82]) == "Ana: 84.00"
    assert describe("Luis", []) == "Luis: no grades"
    assert describe("Marta", [70, 100]) == "Marta: 85.00"
    assert describe("Sol", [100]) == "Sol: 100.00"
    print("All tests passed")
