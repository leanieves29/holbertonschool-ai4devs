---
description: Review the open file
---

# Code Review

Review the currently open file in Visual Studio Code.

The goal is to identify problems, improve code quality, and ensure the code follows project requirements.

## Review Checklist

Check the code in the following order:

### 1. Correctness

- Check for syntax errors.
- Identify logical mistakes.
- Verify that functions produce expected results.
- Check that the code meets the task requirements.

### 2. Security

- Identify potential security vulnerabilities.
- Check input validation.
- Look for unsafe handling of user data.
- Identify hardcoded passwords or sensitive information.

### 3. Error Handling

- Check how invalid inputs are handled.
- Identify missing error handling.
- Check empty or missing values.
- Ensure the program does not crash unexpectedly.

### 4. Readability

- Check variable and function names.
- Identify unnecessary complexity.
- Check indentation and formatting.
- Suggest simpler solutions when appropriate.

### 5. Performance

- Identify unnecessary loops.
- Look for repeated operations.
- Suggest improvements when they provide meaningful benefits.

### 6. Testing

- Identify missing test cases.
- Check edge cases.
- Suggest tests for invalid inputs.
- Verify that acceptance criteria are covered.

## Language-Specific Rules
- For Python files, follow `.github/instructions/python.instructions.md`.
- For JavaScript files, follow `.github/instructions/javascript.instructions.md`.

## How to Report
For each problem, give:
- The line number.
- Severity: high, medium or low.
- What is wrong and why.
- A suggested fix.

Do not change the code. Report only. If there are no problems in a section, say so.
