# Prompt Use Cases

## Code Quality
- **Refactoring**
  - **Goal**: Improve code readability, maintainability, and performance.
  - **Input**: Source function in [LANGUAGE].
  - **Output**: Optimized code + explanation.

- **Style Enforcement**
  - **Goal**: Ensure consistent naming, formatting, and coding standards.
  - **Input**: Code block.
  - **Output**: Rewritten code with consistent style.

- **Code Review**
  - **Goal**: Identify bugs, potential issues, and areas for improvement.
  - **Input**: Code diff or file, plus the project's coding standards.
  - **Output**: Issues ranked by severity, each with a suggested fix.

## Debugging
- **Error Trace Analysis**
  - **Goal**: Identify the source of errors and explain their causes.
  - **Input**: Stack trace plus the failing code block.
  - **Output**: Plain-language explanation of the error and the line that caused it.

- **Root Cause Investigation**
  - **Goal**: Determine the underlying causes of unexpected behavior.
  - **Input**: Bug description, expected vs actual behavior, and recent code changes.
  - **Output**: Ranked list of likely causes, with a step to confirm each.

- **Fix Validation**
  - **Goal**: Verify that proposed fixes resolve issues without introducing new bugs.
  - **Input**: Original buggy code, the proposed fix and the failing test case.
  - **Output**: Verdict on whether the fix works, plus any remaining edge cases.

## Documentation
- **Docstring Generation**
  - **Goal**: Create clear descriptions of functions and classes.
  - **Input**: Function or class with no documentation.
  - **Output**: Docstring covering purpose, parameters, return value and an example.

- **README Creation**
  - **Goal**: Provide instructions for understanding, installing, and using a project.
  - **Input**: Project folder structure and a short description of what it does.
  - **Output**: README with overview, install steps, usage and examples.

- **API Documentation**
  - **Goal**: Explain API endpoints, parameters, responses, and usage examples.
  - **Input**: Endpoint code or route definitions.
  - **Output**: Reference listing each endpoint, its parameters, responses and an example request.

## Testing
- **Unit Test Generation**
  - **Goal**: Create tests to verify that functions work correctly.
  - **Input**: Function plus a description of its expected behavior.
  - **Output**: Test file covering normal cases and failures, in the project's test framework.

- **Edge Case Discovery**
  - **Goal**: Identify unusual inputs and boundary conditions that could cause errors.
  - **Input**: Function signature and a description of valid inputs.
  - **Output**: List of boundary and unusual inputs, each with its expected result.

- **Test Review**
  - **Goal**: Identify gaps in test coverage and improve test effectiveness.
  - **Input**: Existing test file and the code it covers.
  - **Output**: Coverage gaps, weak assertions and suggested improvements.
