# Setup Notes - Copilot Productivity Sprint

This document records the development environment, installed tools, extensions, and AI assistant configuration used during the Copilot Productivity Sprint.

The purpose is to ensure the environment is reproducible and document how AI-assisted and non-AI tasks are performed.

## 1. System

| Item | Details |
|---|---|
| Operating System | Ubuntu 26.04.1 LTS |
| Development Environment | WSL (Windows Subsystem for Linux) |
| Terminal | Bash |
| Architecture | x64 |
| Repository Location | ~/holbertonschool-ai4devs/copilot_productivity_sprint |

## 2. IDE

| Item | Details |
|---|---|
| Editor | Visual Studio Code |
| Version | 1.151.1 |
| Architecture | x64 |
| Commit | 5333c1dd678257d8b3d71cbd683e0923ad2d3d0d |
| Environment | WSL Ubuntu |

## 3. AI Assistant Setup

GitHub Copilot is available through the built-in AI features in Visual Studio Code.

### Installation and Configuration

1. Opened Visual Studio Code.
2. Connected to WSL Ubuntu.
3. Opened the project repository using:

   ```bash
   code .
   ```

4. Confirmed the GitHub Copilot Chat interface appeared in VS Code.
5. Confirmed the Copilot Chat input was available.
6. GitHub account is authenticated.

### Installed AI Assistants

- GitHub Copilot: Built into VS Code.
- Claude Code: Version 2.1.353.

Note: GitHub Copilot does not appear in the WSL extension list because Copilot functionality is integrated into this version of VS Code.

## 4. Extensions

The following extensions were identified using:

```bash
code --list-extensions --show-versions
```

| Extension | Version | Purpose |
|---|---|---|
| Claude Code | 2.1.353 | AI-assisted development |
| GitLens | 19.8.0 | Git history and repository insights |
| Prettier | 12.4.0 | Automatic code formatting |
| Python Debugger | 2026.6.0 | Python debugging |
| Python | 2026.14.0 | Python language support |
| Pylance | 2026.4.1 | Python IntelliSense |
| Python Environments | 1.46.0 | Python environment management |
| CMake Tools | 1.25.10 | CMake project support |
| C/C++ Dev Tools | 0.9.3 | C/C++ development tools |
| C/C++ | 1.36.0 | C/C++ language support |
| C/C++ Extension Pack | 1.5.1 | Additional C/C++ tools |
| C/C++ Themes | 2.0.0 | C/C++ editor themes |

## 5. Tool Versions

| Tool | Version | Command Used |
|---|---|---|
| Git | 2.53.0 | git --version |
| Node.js | v22.22.1 | node --version |
| npm | 9.2.0 | npm --version |
| Python | 3.14.4 | python3 --version |
| VS Code | 1.151.1 | code --version |

### Verification Commands

```bash
lsb_release -d
git --version
node --version
npm --version
python3 --version
code --version
code --list-extensions --show-versions
```

## 6. Verification

### Objective

Verify that GitHub Copilot is available and functioning correctly in Visual Studio Code.

### Initial Verification

1. Opened Visual Studio Code.
2. Connected to WSL Ubuntu.
3. Opened the copilot_productivity_sprint repository.
4. Located the GitHub Copilot Chat interface.
5. Confirmed that the Copilot Chat input box was visible.

### Functional Test

The following prompt will be used to test Copilot:

```text
Write a Python function that adds two numbers.
```

### Expected Suggestion

```python
def add_numbers(a, b):
    return a + b
```

### Actual Result

Copilot Chat (Copilot Fusion selected MAI Code 2 Flash) returned:

```python
def add(a, b):
    return a + b
```

### Verification Status

- VS Code installation: Successful.
- WSL connection: Successful.
- Copilot Chat interface: Visible.
- Copilot response generation: Successful.
- Inline code suggestions: Successful.

## 7. Turning AI Off

For tasks done without AI assistance, all AI features must be disabled. This also means not using ChatGPT, Claude or any other assistant in the browser.

### Disabling GitHub Copilot

1. Open Visual Studio Code.
2. Open Settings using Ctrl + ,.
3. Search for "Disable AI Features".
4. Enable the setting to disable built-in AI functionality.
5. Confirm that AI suggestions are no longer active.

### Disabling Claude Code

1. Open the Extensions panel using Ctrl + Shift + X.
2. Search for Claude Code.
3. Select the extension.
4. Click Disable.
5. Confirm the extension is disabled.

### Re-enabling AI

After completing the tasks without AI:

1. Return to VS Code Settings.
2. Turn off "Disable AI Features".
3. Return to Extensions.
4. Re-enable Claude Code if needed.
5. Verify that AI assistance is available again.
