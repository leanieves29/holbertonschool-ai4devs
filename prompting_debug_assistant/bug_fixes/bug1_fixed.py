#!/usr/bin/python3
"""Add up the numbers from 1 to n (fixed version of bug1.py)."""


def sum_up_to(n):
    """Return 1 + 2 + ... + n."""
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


if __name__ == "__main__":
    tests = [(0, 0), (1, 1), (5, 15), (10, 55)]
    for n, expected in tests:
        actual = sum_up_to(n)
        assert actual == expected, "n={}: expected {}, got {}".format(
            n, expected, actual)
        print("n = {}: {} OK".format(n, actual))
