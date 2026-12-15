# AI Debug Log

## Bug 1 – bug1.py
**Prompt Used**: This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it? (code and output n = 1, 5, 10 printing 0, 10, 45 included)  
**AI Diagnosis**: `range(1, n)` stops one number before n, so n is never added. For n = 5 it adds 1+2+3+4 = 10 instead of 15, and for n = 1 the range is empty so the result is 0.  
**Suggested Fix**: Change to `range(1, n + 1)`.  
**Alternative Fixes Tested**: `return n * (n + 1) // 2` and `return sum(range(1, n + 1))`.  
**Result**: All three fixes work as expected and print 1, 15, 55.  

## Bug 2 – bug2.js
**Prompt Used**: This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it? (code and output 9 and 0 included)  
**AI Diagnosis**: `largest` starts at 0, which is a guess and not a value from the list. When every number is negative, nothing is greater than 0, so the `if` never runs and 0 is returned.  
**Suggested Fix**: Start from the first item: `let largest = numbers[0];`.  
**Alternative Fixes Tested**: `let largest = -Infinity;` and `return Math.max(...numbers);`.  
**Result**: All three fixes work and print 9 and -3. My first try at `-Infinity` had no minus sign, so it printed Infinity twice, because nothing is bigger than Infinity. Adding the minus fixed it.


## Bug 3 – bug3.c
**Prompt Used**: This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it? (code and the compiler error `bug3.c:15:50: error: expected ';' before 'else'` included)  
**AI Diagnosis**: The first `printf` is missing its semicolon. In C every statement ends with `;`. The compiler only notices at `else`, because it is still waiting for the statement to finish, so the error message points at `else` while the real mistake is at the end of line 15.  
**Suggested Fix**: Add the semicolon: `printf("%d is even\n", i);`.  
**Alternative Fixes Tested**: Adding braces around both branches, and one `printf("%d is %s\n", i, (i % 2 == 0) ? "even" : "odd");`.  
**Result**: All three fixes compile and print 1 is odd through 10 is even. While testing I made two slips: a `}` where `{` belonged, and a missing `#include <stdio.h>`. Both showed up as compiler errors or warnings, so I read them from the line number first.


## Bug 4 – bug4.py
**Prompt Used**: This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it? (code and the traceback ending in `ZeroDivisionError: division by zero` included)  
**AI Diagnosis**: Luis has an empty list, so `len(grades)` is 0 and `total / 0` raises `ZeroDivisionError` at line 10, called from line 20. The program crashes at Luis, so Marta is never reached. The function assumes every list has at least one grade.  
**Suggested Fix**: Check in the main loop before calling `average`: `if grades:` print the average, `else:` print `no grades`.  
**Alternative Fixes Tested**: A guard inside `average` (`if not grades: return 0`), and a `try` / `except ZeroDivisionError` around the `print`.  
**Result**: All three fixes work. The `if grades` check and the `try` / `except` print `Luis: no grades`, and the guard prints `Luis: 0.00`, so Marta prints `85.00` in each case. When I tested the guard together with the `try` / `except`, the `except` never ran, so each fix has to be tested on its own. The guard returns 0, which isn't a real average, so the other two are better.


## Bug 5 – bug5.js
**Prompt Used**: This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it? (code and output `Total: $0102.505`, expected 17.5, included)  
**AI Diagnosis**: The prices in the cart are strings because of the quotes. In JavaScript, `number + string` joins them as text, so the total is built as '0', '010', '0102.50', '0102.505'. There is no error message, only a wrong answer, so the prices must become numbers before they are added.  
**Suggested Fix**: Convert each price with `Number`: `total = total + Number(price);`.  
**Alternative Fixes Tested**: `total = total + parseFloat(price);` and `prices.reduce((sum, price) => sum + Number(price), 0)` instead of the loop.  
**Result**: All three fixes work and print `Total: $17.5`. My first attempt at the `reduce` version left the old loop under it as loose code, which Node would reject, so I removed it and tested again.
