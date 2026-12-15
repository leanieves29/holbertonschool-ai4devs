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

## How to run

```bash
python3 bug_snippets/bug1.py
node bug_snippets/bug2.js
gcc -fsyntax-only bug_snippets/bug3.c
python3 bug_snippets/bug4.py
node bug_snippets/bug5.js
```

The snippets keep their bugs on purpose. Errors and wrong output are expected.
