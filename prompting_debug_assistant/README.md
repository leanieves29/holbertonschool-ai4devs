# Prompting Debug Assistant

Practice debugging with an AI assistant. This folder holds five small programs, each with one known bug, plus a log of what the AI said about each one.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** AI-assisted debugging and fix validation
- **Languages:** Python, JavaScript, C

## Files

| File | Description |
| --- | --- |
| [README.md](./README.md) | Overview of this project |
| [bug_snippets/bug_descriptions.md](./bug_snippets/bug_descriptions.md) | Intended behavior and symptom of each bug |
| [bug_snippets/ai_debug_log.md](./bug_snippets/ai_debug_log.md) | AI diagnosis and fix for each bug |
| [bug_fixes/](./bug_fixes) | Corrected version of each snippet, each with its own test cases |
| [bug_fixes/fix_validation.md](./bug_fixes/fix_validation.md) | Inputs, expected outputs and actual outputs for every fix |
| [bug_reports.md](./bug_reports.md) | Report for each bug: summary, root cause, resolution and lessons learned |
| [reflection.md](./reflection.md) | How well AI helped, and where human judgment was needed |

## Bug Snippets

| Snippet | Language | Bug type |
| --- | --- | --- |
| [bug1.py](./bug_snippets/bug1.py) | Python | Off-by-one |
| [bug2.js](./bug_snippets/bug2.js) | JavaScript | Logical error |
| [bug3.c](./bug_snippets/bug3.c) | C | Syntax error |
| [bug4.py](./bug_snippets/bug4.py) | Python | Runtime exception |
| [bug5.js](./bug_snippets/bug5.js) | JavaScript | Data type misuse |

## Usage

Run the original snippets. They keep their bugs on purpose, so errors and wrong output are expected:

```bash
python3 bug_snippets/bug1.py
node bug_snippets/bug2.js
gcc -fsyntax-only bug_snippets/bug3.c
python3 bug_snippets/bug4.py
node bug_snippets/bug5.js
```

Run the fixes:

```bash
python3 bug_fixes/bug1_fixed.py
node bug_fixes/bug2_fixed.js
gcc -Wall -Wextra -Werror bug_fixes/bug3_fixed.c -o /tmp/bug3_fixed && /tmp/bug3_fixed
python3 bug_fixes/bug4_fixed.py
node bug_fixes/bug5_fixed.js
```

## Author

**Lea** · [GitHub: leanieves29](https://github.com/leanieves29)
