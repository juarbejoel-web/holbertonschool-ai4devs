# Prompt Use Cases

Common coding situations where a reusable prompt pattern gives better, more consistent AI output than an ad-hoc question. There are 4 categories and 12 use cases. Each one has a matching template in `prompts/`.

## Code Quality
- **Refactoring**
  - **Goal**: Improve readability, structure and performance without changing behavior
  - **Input**: Source function or module in [LANGUAGE]
  - **Output**: Refactored code + a list of changes and why each one helps

- **Style Enforcement**
  - **Goal**: Enforce consistent naming, formatting and conventions (e.g. PEP 8, Betty, Airbnb)
  - **Input**: Code block + the style guide to follow
  - **Output**: Rewritten code that follows the style guide + a list of violations fixed

- **Code Review**
  - **Goal**: Catch bugs, security risks and maintainability problems before merge
  - **Input**: Diff or code block + context on what the change is meant to do
  - **Output**: Review comments grouped by severity (blocker / should fix / nit), each with a suggested fix

## Debugging
- **Error Explanation**
  - **Goal**: Understand what an error message or stack trace means and fix it
  - **Input**: Error message / stack trace + the code that produced it
  - **Output**: Plain-language cause, the exact line at fault, and the corrected code

- **Root Cause Analysis**
  - **Goal**: Find why code runs without errors but gives wrong results
  - **Input**: Code + expected behavior + actual behavior + sample input
  - **Output**: Step-by-step trace to the root cause, the fix, and a test that reproduces the bug

- **Performance Diagnosis**
  - **Goal**: Find out why code is slow or uses too much memory
  - **Input**: Code + input size + observed timing or profiler output
  - **Output**: Bottleneck identified, time/space complexity before and after, optimized code

## Documentation
- **Docstring Generation**
  - **Goal**: Add accurate docstrings / comments in the project's format
  - **Input**: Functions or classes + the docstring style (Google, NumPy, JSDoc, Betty)
  - **Output**: The same code with complete docstrings (params, return, raises)

- **README Generation**
  - **Goal**: Produce a clear README for a project or folder
  - **Input**: File list, main entry points, and a short project description
  - **Output**: README.md with description, requirements, usage, examples and file table

- **Code Explanation**
  - **Goal**: Understand unfamiliar or legacy code quickly
  - **Input**: Code block + the reader's experience level
  - **Output**: Summary, line-by-line walkthrough of the key parts, and gotchas to watch for

## Testing
- **Unit Test Generation**
  - **Goal**: Create tests that check a function's behavior
  - **Input**: Function in [LANGUAGE] + test framework (pytest, unittest, Jest)
  - **Output**: A ready-to-run test file covering normal, edge and error cases

- **Edge Case Discovery**
  - **Goal**: Find inputs most likely to break the code before users do
  - **Input**: Function + its intended contract (inputs, outputs, constraints)
  - **Output**: Table of edge cases with the expected result and whether the current code handles it

- **Test Data Generation**
  - **Goal**: Create realistic mock data or fixtures for testing
  - **Input**: Data schema / model + number of records + constraints
  - **Output**: Fixture data in the requested format (JSON, CSV, SQL inserts), including invalid records
