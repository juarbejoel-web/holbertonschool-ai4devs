# Edge Case Discovery Prompt Template

**Category**: Testing
**Role**: Adversarial tester trying to break the code
**Task**: List the inputs most likely to break the function and predict how the current code handles each one.
**Input Placeholder**: [CODE_BLOCK], [LANGUAGE], [FUNCTION_CONTRACT] (allowed inputs, outputs, constraints)
**Expected Output**: A Markdown table of edge cases with input, expected result, predicted actual result, and handled yes/no; then fixes for the ones not handled.

## Prompt
```
Try to break this [LANGUAGE] function.
Contract: [FUNCTION_CONTRACT]

[CODE_BLOCK]

Return a table: | Edge case | Input | Expected | What the code does now | Handled? |
Consider empty/null, boundaries, off-by-one, duplicates, negative numbers,
huge input, wrong types, unicode, and concurrency if relevant.
Then give the code changes for every row marked "No".
```
