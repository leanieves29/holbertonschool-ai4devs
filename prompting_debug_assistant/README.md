# Prompting Debug Assistant

Practice debugging with an AI assistant. This folder holds five small programs, each with one known bug, plus a log of what the AI said about each one.

## Files

| File | Language | Bug type |
|---|---|---|
| bug1.py | Python | off-by-one |
| bug2.js | JavaScript | logical error |
| bug3.c | C | syntax error |
| bug4.py | Python | runtime exception |
| bug5.js | JavaScript | data type misuse |

- `bug_snippets/bug_descriptions.md` describes the intended behavior and symptom of each bug.
- `bug_snippets/ai_debug_log.md` records the AI diagnosis and fix for each bug.
- `bug_fixes/` holds the corrected version of each snippet (`bug1_fixed.py` to `bug5_fixed.js`), each with its own test cases.
- `bug_fixes/fix_validation.md` records the inputs, expected outputs and actual outputs for every fix.
- `bug_reports.md` has a structured report for each bug: summary, root cause, resolution (AI suggestion and manual edits) and lessons learned.
- `reflection.md` is a short reflection on how well AI helped with debugging, and where human judgment was needed.

## How to run

```bash
python3 bug_snippets/bug1.py
node bug_snippets/bug2.js
gcc -fsyntax-only bug_snippets/bug3.c
python3 bug_snippets/bug4.py
node bug_snippets/bug5.js
```
## How to run the fixes

```bash
python3 bug_fixes/bug1_fixed.py
node bug_fixes/bug2_fixed.js
gcc -Wall -Wextra -Werror bug_fixes/bug3_fixed.c -o /tmp/bug3_fixed && /tmp/bug3_fixed
python3 bug_fixes/bug4_fixed.py
node bug_fixes/bug5_fixed.js
```

The snippets keep their bugs on purpose. Errors and wrong output are expected.
