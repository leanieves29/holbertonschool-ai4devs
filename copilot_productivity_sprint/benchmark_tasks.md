# Benchmark Tasks

These benchmark tasks measure coding speed, accuracy, and problem-solving skills when completing programming challenges with and without GitHub Copilot.

Each task is designed to take approximately 15–30 minutes and includes clear requirements, inputs, outputs, and acceptance criteria.

## Task 1 - Create a User API Endpoint

**Estimated Time**: 15–30 minutes

**Language**: Python

**Skills**: API development and input validation

**Requirements**:
- Create a REST API endpoint using Flask.
- Implement POST /users.
- Accept a user's name and email address.
- Validate that both fields are provided.
- Reject empty names and invalid email addresses.
- Generate a unique ID for each user.
- Store users in memory without a database.

**Inputs**:

A JSON object containing a name and email.

Example:

```json
{
  "name": "Alex",
  "email": "alex@example.com"
}
```

**Outputs**:

A JSON object containing the created user's information.

Example:

```json
{
  "id": 1,
  "name": "Alex",
  "email": "alex@example.com"
}
```

**Acceptance Criteria**:
- [ ] POST /users accepts valid JSON data.
- [ ] Returns HTTP status 201 when a user is created.
- [ ] Returns HTTP status 400 when a required field is missing.
- [ ] A valid email has no spaces, one @, text before it, and a domain containing a dot.
- [ ] Returns HTTP status 400 for empty or whitespace-only names.
- [ ] Each successfully created user receives a unique ID.
- [ ] The API returns the created user as JSON.

## Task 2 - Count Word Frequencies

**Estimated Time**: 15–20 minutes

**Language**: Python

**Skills**: String manipulation, dictionaries, and loops

**Requirements**:
- Create a Python function named count_words().
- Accept a string containing text.
- Count how many times each word appears.
- Ignore uppercase and lowercase differences.
- Ignore punctuation marks.
- Return the results as a dictionary.
- Handle empty strings without errors.

**Inputs**:

A string containing words and punctuation.

Example:

```python
"Hello, world! Hello Python."
```

**Outputs**:

A dictionary containing each word and its frequency.

Example:

```python
{
    "hello": 2,
    "world": 1,
    "python": 1
}
```

**Acceptance Criteria**:
- [ ] Function accepts a string as input.
- [ ] Correctly counts repeated words.
- [ ] Treats uppercase and lowercase words as identical.
- [ ] Keeps apostrophes inside words, so "don't" counts as one word.
- [ ] Returns results as a dictionary.
- [ ] Returns an empty dictionary for empty input.

**Example Test Cases**:

```python
count_words("Hello Hello")
# Expected: {"hello": 2}

count_words("Apple apple APPLE")
# Expected: {"apple": 3}

count_words("cat, dog. cat!")
# Expected: {"cat": 2, "dog": 1}

count_words("")
# Expected: {}
```

## Task 3 - Validate Signup Form Data

**Estimated Time**: 15–25 minutes

**Language**: JavaScript

**Skills**: Form validation, conditional statements, and error handling

**Requirements**:
- Create a JavaScript function named validateSignup().
- Accept an object containing username, email, and password.
- Validate that the username contains at least 3 characters.
- Validate that the email has a valid basic format.
- Validate that the password contains at least 8 characters.
- Return validation results.
- Return errors when validation fails, in the order username, email, password.
- Handle missing fields without crashing.

**Inputs**:

A JavaScript object containing signup information.

Example:

```javascript
{
    username: "alex",
    email: "alex@example.com",
    password: "secure123"
}
```

**Outputs**:

An object indicating whether the form is valid.

Example of valid output:

```javascript
{
    valid: true,
    errors: []
}
```

Example of invalid output:

```javascript
{
    valid: false,
    errors: ["username", "password"]
}
```

**Acceptance Criteria**:
- [ ] Function accepts a JavaScript object.
- [ ] Username must contain at least 3 characters.
- [ ] A valid email has no spaces, one @, text before it, and a domain containing a dot.
- [ ] Password must contain at least 8 characters.
- [ ] Returns valid: true when all fields are valid.
- [ ] Returns valid: false when validation fails.
- [ ] Returns an array identifying invalid fields.
- [ ] Handles missing fields without throwing errors.

**Example Test Cases**:

```javascript
validateSignup({
    username: "alex",
    email: "alex@example.com",
    password: "secure123"
});

// Expected:
// { valid: true, errors: [] }
```

```javascript
validateSignup({
    username: "ab",
    email: "alex@example.com",
    password: "secure123"
});

// Expected:
// { valid: false, errors: ["username"] }
```

```javascript
validateSignup({
    username: "alex",
    email: "invalid-email",
    password: "123"
});

// Expected:
// { valid: false, errors: ["email", "password"] }
```

## Benchmark Method

Each task will be completed twice:

1. Without AI assistance.
2. With GitHub Copilot assistance.

The same requirements and acceptance criteria will be used for both attempts.

**Limitation**: each task is solved without AI first, so familiarity may also reduce the time of the AI-assisted attempt.

The following measurements will be recorded:

| Metric | Description |
|---|---|
| Completion Time | Minutes required to complete the task |
| Correctness | Number of acceptance criteria successfully met |
| Errors | Number of errors encountered during implementation |
| Debugging Time | Time spent identifying and fixing errors |
| AI Assistance | Whether GitHub Copilot was enabled or disabled |

## Expected Results

The benchmark will help determine whether GitHub Copilot improves:

- Coding speed.
- Code correctness.
- Problem-solving efficiency.
- Debugging productivity.
- Overall development workflow.

Results from AI-assisted and non-AI attempts will be compared to evaluate productivity differences.
