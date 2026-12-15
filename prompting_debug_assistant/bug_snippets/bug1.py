#!/usr/bin/python3
"""Add up the numbers from 1 to n."""


def sum_up_to(n):
    """Return 1 + 2 + ... + n."""
    total = 0
    for number in range(1, n):
        total += number
    return total


if __name__ == "__main__":
    for n in [1, 5, 10]:
        print("n = {}: {}".format(n, sum_up_to(n)))
