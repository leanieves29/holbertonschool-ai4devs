# Bug Reports

## Bug Report – bug1.py
- **File**: `bug1.py` (fixed version: `bug_fixes/bug1_fixed.py`)  
- **Summary**: Off-by-one error. `sum_up_to(5)` returned 10 instead of 15, and `sum_up_to(1)` returned 0 instead of 1.  
- **Root Cause**: `range(1, n)` stops one number before `n`, so `n` is never added to the total.  
- **Resolution**:  
  - **AI-generated**: change the loop to `range(1, n + 1)`. The AI also suggested `n * (n + 1) // 2` and `sum(range(1, n + 1))`, and I tested all three.  
  - **Manual**: I typed the fix by hand in `bug1_fixed.py` and added assertions for n = 0, 1, 5 and 10.  
- **Lesson Learned**: `range` includes its start and excludes its stop. Always test the smallest inputs (0 and 1) and one value with a known answer.  

Before:

```python
for number in range(1, n):
```

After:

```python
for number in range(1, n + 1):
```

## Bug Report – bug2.js
- **File**: `bug2.js` (fixed version: `bug_fixes/bug2_fixed.js`)  
- **Summary**: Logical error. `findLargest([-8, -3, -12])` returned 0 instead of -3.  
- **Root Cause**: `largest` started at 0, which is a guess and not a value from the list. When every number is negative, nothing is greater than 0, so the `if` never runs.  
- **Resolution**:  
  - **AI-generated**: start from the first item, `let largest = numbers[0];`. The AI also suggested `-Infinity` and `Math.max(...numbers)`, and I tested all three.  
  - **Manual**: my first `-Infinity` had no minus sign and returned `Infinity` twice. I fixed that typo. I also added tests for one number, equal negatives and the empty list, where the function returns `undefined`.  
- **Lesson Learned**: Initialize a running maximum from the data, not from a made-up value. Always test with negative numbers and an empty list.  

Before:

```javascript
let largest = 0;
```

After:

```javascript
let largest = numbers[0];
```


## Bug Report – bug3.c
- **File**: `bug3.c` (fixed version: `bug_fixes/bug3_fixed.c`)  
- **Summary**: Syntax error. The program did not compile: `bug3.c:15:50: error: expected ';' before 'else'`.  
- **Root Cause**: The first `printf` in the `if` branch had no semicolon. The compiler is still waiting for the statement to end when it reaches `else`, so it reports the problem there, even though the mistake is at the end of line 15.  
- **Resolution**:  
  - **AI-generated**: add the semicolon, `printf("%d is even\n", i);`. The AI also suggested braces around both branches and a single `printf` with a ternary, and I tested all three.  
  - **Manual**: I typed each version by hand. While typing the braces version I wrote a `}` where `{` belonged, and my ternary version had no `#include <stdio.h>`. I caught both when reading the code. I checked the final file with `gcc -Wall -Wextra -Werror` and counted 10 output lines with `wc -l`.  
- **Lesson Learned**: Read a compiler error from its line number first, but remember the compiler reports where it noticed the problem, which can be just after the real mistake. Every `{` needs a matching `}`.  

Before:

```c
printf("%d is even\n", i)
```

After:

```c
printf("%d is even\n", i);
```

## Bug Report – bug4.py
- **File**: `bug4.py` (fixed version: `bug_fixes/bug4_fixed.py`)  
- **Summary**: Runtime exception. The program printed `Ana: 84.00`, then crashed with `ZeroDivisionError: division by zero`, so Marta was never reached.  
- **Root Cause**: Luis has an empty list of grades, so `len(grades)` is 0 and `total / len(grades)` divides by zero. The function assumed every list has at least one grade.  
- **Resolution**:  
  - **AI-generated**: check `if grades:` before calling `average`, and print `no grades` otherwise. The AI also suggested a guard inside `average` that returns 0, and a `try` / `except ZeroDivisionError`. I tested all three.  
  - **Manual**: I moved the check into a new helper, `describe(name, grades)`, so its returned text can be tested with `assert`. When I tested the guard and the `try` / `except` together, the `except` never ran, so I tested each fix alone. I also added a one-grade case.  
- **Lesson Learned**: Always ask what happens when the input is empty. Test each fix on its own, because one working fix can hide another. Returning 0 for an empty list gives a misleading average.  

Before:

```python
print("{}: {:.2f}".format(name, average(grades)))
```

After:

```python
print(describe(name, grades))
```

## Bug Report – bug5.js
- **File**: `bug5.js` (fixed version: `bug_fixes/bug5_fixed.js`)  
- **Summary**: Data type misuse. `getTotal(['10', '2.50', '5'])` printed `Total: $0102.505` instead of 17.5, with no error message.  
- **Root Cause**: The prices are strings because of the quotes. In JavaScript, `number + string` joins them as text instead of adding them.  
- **Resolution**:  
  - **AI-generated**: convert each price with `Number(price)`. The AI also suggested `parseFloat(price)` and a `reduce` version, and I tested all three.  
  - **Manual**: when I tested the `reduce` version I left the old loop under it as loose code, which Node would reject. I removed it. I also added tests for an empty cart and for a cart that mixes a number and a string.  
- **Lesson Learned**: Wrong output with no error message is the hardest kind of bug to notice, so test with real values. Convert types before doing arithmetic.  

Before:

```javascript
total = total + price;
```

After:

```javascript
total = total + Number(price);
```
