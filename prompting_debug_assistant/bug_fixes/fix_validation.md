# Fix Validation

## Bug 1 – bug1_fixed.py
**Fix applied**: `range(1, n)` changed to `range(1, n + 1)`.  
**How it was tested**: assertions in the file, run with `python3 bug1_fixed.py`.  
**Manual tweaks beyond the AI suggestion**: added the edge case n = 0.  

- **Input**: n = 0  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅  

- **Input**: n = 1  
- **Expected Output**: 1  
- **Actual Output**: 1 ✅  

- **Input**: n = 5  
- **Expected Output**: 15  
- **Actual Output**: 15 ✅  

- **Input**: n = 10  
- **Expected Output**: 55  
- **Actual Output**: 55 ✅  

## Bug 2 – bug2_fixed.js
**Fix applied**: `let largest = 0;` changed to `let largest = numbers[0];`.  
**How it was tested**: `assert.strictEqual` in the file, run with `node bug2_fixed.js`.  
**Manual tweaks beyond the AI suggestion**: added the edge cases of one number, equal negatives and the empty list. For `[]` the function returns `undefined`, because there is no largest number.

- **Input**: [3, 9, 2]  
- **Expected Output**: 9  
- **Actual Output**: 9 ✅

- **Input**: [-8, -3, -12]  
- **Expected Output**: -3  
- **Actual Output**: -3 ✅  

- **Input**: [5]  
- **Expected Output**: 5  
- **Actual Output**: 5 ✅  

- **Input**: [-1, -1]  
- **Expected Output**: -1  
- **Actual Output**: -1 ✅  

- **Input**: []  
- **Expected Output**: undefined  
- **Actual Output**: undefined ✅

## Bug 3 – bug3_fixed.c
**Fix applied**: added the missing semicolon after the first `printf`.  
**How it was tested**: compiled with `gcc -Wall -Wextra -Werror` (no warnings or errors), then ran the program and counted the lines with `wc -l`.  
**Manual tweaks beyond the AI suggestion**: none.  

- **Input**: compile with `gcc -Wall -Wextra -Werror bug3_fixed.c`  
- **Expected Output**: no warnings and no errors  
- **Actual Output**: the compiler printed nothing ✅  

- **Input**: loop value i = 1  
- **Expected Output**: 1 is odd  
- **Actual Output**: 1 is odd ✅  

- **Input**: loop value i = 2  
- **Expected Output**: 2 is even  
- **Actual Output**: 2 is even ✅  

- **Input**: loop value i = 9  
- **Expected Output**: 9 is odd  
- **Actual Output**: 9 is odd ✅  

- **Input**: loop value i = 10  
- **Expected Output**: 10 is even  
- **Actual Output**: 10 is even ✅

- **Input**: output piped to `wc -l`  
- **Expected Output**: 10  
- **Actual Output**: 10 ✅

## Bug 4 – bug4_fixed.py
**Fix applied**: check `if grades:` before calling `average`, and print `no grades` for an empty list.  
**How it was tested**: assertions in the file, run with `python3 bug4_fixed.py`.  
**Manual tweaks beyond the AI suggestion**: moved the check into a new helper, `describe(name, grades)`, so its returned text can be tested with `assert`. Added the one-grade edge case.  

- **Input**: describe("Ana", [90, 80, 82])  
- **Expected Output**: Ana: 84.00  
- **Actual Output**: Ana: 84.00 ✅  

- **Input**: describe("Luis", [])  
- **Expected Output**: Luis: no grades  
- **Actual Output**: Luis: no grades ✅  

- **Input**: describe("Marta", [70, 100])  
- **Expected Output**: Marta: 85.00  
- **Actual Output**: Marta: 85.00 ✅  

- **Input**: describe("Sol", [100])  
- **Expected Output**: Sol: 100.00  
- **Actual Output**: Sol: 100.00 ✅  

## Bug 5 – bug5_fixed.js
**Fix applied**: `total + price` changed to `total + Number(price)`.  
**How it was tested**: `assert.strictEqual` in the file, run with `node bug5_fixed.js`.  
**Manual tweaks beyond the AI suggestion**: added the empty cart and the mixed number-and-string cart.  

- **Input**: ['10', '2.50', '5']  
- **Expected Output**: 17.5  
- **Actual Output**: 17.5 ✅  

- **Input**: ['1', '2', '3']  
- **Expected Output**: 6  
- **Actual Output**: 6 ✅  

- **Input**: []  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅  

- **Input**: [4, '6']  
- **Expected Output**: 10  
- **Actual Output**: 10 ✅
