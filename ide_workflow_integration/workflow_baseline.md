# Workflow Baseline

**Date:** December 22, 2026

This document establishes my development workflow and productivity baseline for the IDE Workflow Integration module. I will use it to compare my workflow before and after integrating AI tools into my IDE.

## Current IDE Setup

- **System:** Ubuntu 26.04.1 LTS on WSL, x64, Bash terminal
- **Editor:** Visual Studio Code 1.151.1
- **Languages and tools:** Python 3.14.4, Node.js v22.22.1, npm 9.2.0, Git 2.53.0
- **AI assistants:** GitHub Copilot (chat and inline suggestions verified), Claude Code 2.1.353
- **Repository:** `~/holbertonschool-ai4devs`

### Extensions (WSL)

| Extension | Version | Purpose |
|---|---|---|
| Claude Code | 2.1.353 | AI-assisted coding |
| GitLens | 19.8.0 | Git history and insights |
| Prettier | 12.4.0 | Code formatting |
| Python | 2026.14.0 | Python support |
| Pylance | 2026.4.1 | Python IntelliSense |
| Python Debugger | 2026.6.0 | Python debugging |
| Python Environments | 1.46.0 | Environment management |
| CMake Tools | 1.25.10 | CMake support |
| C/C++ | 1.36.0 | C/C++ language support |
| C/C++ Dev Tools | 0.9.3 | C/C++ development tools |
| C/C++ Extension Pack | 1.5.1 | C/C++ tool bundle |
| C/C++ Themes | 2.0.0 | Editor themes |

## Current Workflow

1. Read the task and identify its inputs, outputs and expected file.
2. Open the WSL terminal, go to the module folder and open VS Code.
3. Plan the structure of the file before writing it.
4. Write the content, using an AI assistant for explanations and review.
5. Test or check the work against the task requirements.
6. Commit and push with Git.
7. Run the checker, fix any problems and log the task in Notion.

## Pain Points

1. **Editing the wrong file:** I changed `setup_notes.md` by mistake and had to restore it with Git.
2. **Missed requirement details:** the checker flagged the price minimum in my API specification, so I had to fix it and push again.
3. **Repetitive documentation:** notes, READMEs and logs repeat the same setup details and take time away from coding.

## Productivity Metrics

Early values from a small sample, taken on December 22, 2026.

| Metric | Value | How It Was Measured |
|---|---|---|
| Average task completion time | About 70 minutes | Two tasks on December 22, with AI help |
| Commits per week | 16 | git log, last 7 days, this repository only |
| Bug fix turnaround | Up to 24 minutes | One fix on December 21, original commit to fix commit |

## Baseline Summary

My workflow runs in VS Code on WSL with AI assistance. The main problems are editing mistakes, missed requirement details and repetitive documentation. I will measure these three metrics again after integrating new tools.
