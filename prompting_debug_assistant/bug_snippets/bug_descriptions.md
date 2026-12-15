# Bug Descriptions

## Bug 1 - bug1.py
- **Intended behavior**: return 1 + 2 + ... + n.
- **Issue type**: off-by-one error.
- **Symptom**: n = 1, 5, 10 prints 0, 10, 45 instead of 1, 15, 55.

## Bug 2 - bug2.js
- **Intended behavior**: return the largest number in a list.
- **Issue type**: logical error.
- **Symptom**: `[-8, -3, -12]` returns 0 instead of -3.

## Bug 3 - bug3.c
- **Intended behavior**: print 1 to 10 and say whether each is even or odd.
- **Issue type**: syntax error.
- **Symptom**: the compiler says `expected ';' before 'else'`.

## Bug 4 - bug4.py
- **Intended behavior**: print each student's average grade.
- **Issue type**: runtime exception.
- **Symptom**: prints `Ana: 84.00`, then `ZeroDivisionError: division by zero` at Luis, who has an empty list.

## Bug 5 - bug5.js
- **Intended behavior**: return the total price of a shopping cart.
- **Issue type**: data type misuse.
- **Symptom**: prints `Total: $0102.505` instead of 17.5.
