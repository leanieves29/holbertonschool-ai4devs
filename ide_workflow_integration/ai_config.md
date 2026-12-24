# AI Configuration

## Assistant and Version
GitHub Copilot, built into Visual Studio Code 1.151.1 on WSL (Ubuntu).

## Settings
`ide_workflow_integration/settings.json` records my settings:
- Copilot is enabled for Python and JavaScript.
- Python uses 4-space indentation.
- JavaScript uses 2-space indentation and Prettier.

A copy is in the project root as `settings.json`, as the task asks. Both copies are for documentation: VS Code only applies workspace settings from `.vscode/settings.json`.

## Language Rules
- Python: `.github/instructions/python.instructions.md`
- JavaScript: `.github/instructions/javascript.instructions.md`

## Code Review Workflow
`.github/prompts/code-review.prompt.md` reviews the open file for correctness, security, error handling, readability, performance and testing. It reports problems without changing code.

## How to Test It
1. Open a code file.
2. Type `/code-review` in Copilot Chat.
3. Check that the report gives line numbers and severity.

## Test Result

I ran `/code-review` on `prompting_debug_assistant/bug_snippets/bug1.py`. It reported:
- **High:** an off-by-one error, `range(1, n)` excludes `n`.
- **Low:** missing type hints, referring to my Python instructions.
- **Low:** no test for the `n=0` boundary case.

It reviewed the file and suggested fixes, which confirms the workflow and the Python rules are working.
