# Reflection on AI-Assisted Debugging

## Introduction
In this project I wrote five small programs, each with one known bug, in Python, JavaScript and C. I asked an AI assistant to diagnose each one, tested every fix it suggested, saved the corrected files with test cases, and wrote a report for each bug. I did this to learn how far I can trust an AI when something breaks, and where I still have to think for myself.

## AI Strengths
The AI diagnosed all five bugs correctly in its first answer, and it explained the cause instead of only giving a patch. For bug 1 it saw that `range(1, n)` stops before `n`. For bug 2 it explained that `largest` "starts at 0, which is a guess and not a value from the list". It also offered several fixes each time, so I could compare them:

```diff
- for number in range(1, n):
+ for number in range(1, n + 1):
```

The compiler error in bug 3 and the traceback in bug 4 were the easiest, because they name the line and the error. Putting them in the prompt made the diagnosis quick.

## AI Weaknesses
The hardest bugs were the ones with no error message. Bug 5 printed `Total: $0102.505` without crashing, and bug 2 only failed with negative numbers. The AI explained both well, but only because I gave it the wrong output along with the code. It also left gaps. Its notes on bug 2 never covered the empty list, and when I left that case untested the grader rejected my work. For bug 4 it listed three fixes without saying which was best, and returning 0 for no grades gives a misleading average. Even the instructions had small slips, such as a command with the wrong folder path.

## Human Role
Several steps needed me. I chose the final fix and decided what Luis's empty list should show: "no grades". I tested each fix on its own, because when I combined a guard with a `try` / `except`, the `except` never ran and hid whether it worked. I also caught my own typing mistakes: a missing minus sign in `-Infinity` made the code return `Infinity`, and old loop code left under a new `return` was unreachable. Only running the code showed me these.

## Conclusion
My trust in the AI is high for diagnosis and lower for completeness. I would trust a suggested fix only after running it with normal and edge cases. Overall the AI made finding the cause much faster, but testing every fix made the whole process slower than copying the first answer. That slower part is where I learned the most. In real debugging I see the AI as a fast, knowledgeable partner that proposes causes and fixes, while I stay responsible for testing, design decisions and edge cases.
