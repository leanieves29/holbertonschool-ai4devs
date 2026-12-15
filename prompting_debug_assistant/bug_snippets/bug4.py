#!/usr/bin/python3
"""Print the average grade of each student."""


def average(grades):
    """Return the average of a list of grades."""
    total = 0
    for grade in grades:
        total += grade
    return total / len(grades)


if __name__ == "__main__":
    students = {
        "Ana": [90, 80, 82],
        "Luis": [],
        "Marta": [70, 100],
    }
    for name, grades in students.items():
        print("{}: {:.2f}".format(name, average(grades)))
