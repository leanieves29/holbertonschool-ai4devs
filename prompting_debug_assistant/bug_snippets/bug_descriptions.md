## Bug 1 – bug1.py
**Intended Behavior**: Return 1 + 2 + ... + n.  
**Issue Type**: Off-by-one error.  
**Notes**: `range(1, n)` stops before n, so n = 1, 5, 10 prints 0, 10, 45 instead of 1, 15, 55.  

## Bug 2 – bug2.js
**Intended Behavior**: Return the largest number in a list.  
**Issue Type**: Logical error.  
**Notes**: Starting at 0 fails when every number is negative: `[-8, -3, -12]` returns 0 instead of -3.  

## Bug 3 – bug3.c
**Intended Behavior**: Print 1 to 10 and say whether each is even or odd.  
**Issue Type**: Syntax error.  
**Notes**: The first `printf` is missing its semicolon, so the compiler says `expected ';' before 'else'`.  

## Bug 4 – bug4.py
**Intended Behavior**: Print each student's average grade.  
**Issue Type**: Runtime exception.  
**Notes**: Luis has an empty list, so `len(grades)` is 0 and Python raises `ZeroDivisionError`.  

## Bug 5 – bug5.js
**Intended Behavior**: Return the total price of a shopping cart.  
**Issue Type**: Data type misuse.  
**Notes**: The prices are strings, so `+` joins them as text and prints `$0102.505` instead of 17.5.
