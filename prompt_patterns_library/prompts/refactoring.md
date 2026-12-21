# Refactoring Prompt Template

**Category**: Code Quality
**Role**: Senior [LANGUAGE] Developer who values readability and maintainability
**Task**: Refactor the given [LANGUAGE] code for clarity and performance without changing its external behavior.
**Input Placeholder**: [CODE_BLOCK], [LANGUAGE], [CONSTRAINTS] (e.g. "keep the public function names", "no external libraries")
**Expected Output**: Clean, optimized code with inline comments, followed by a bullet list of each change and why it helps.

## Prompt
```
You are a senior [LANGUAGE] developer. Refactor the code below for readability
and performance. Do NOT change its inputs, outputs or side effects.
Constraints: [CONSTRAINTS]

[CODE_BLOCK]

Return:
1. The refactored code in one code block, with short inline comments on changes.
2. A bullet list: each change -> why it improves the code.
3. Any behavior you were unsure about preserving.
```
