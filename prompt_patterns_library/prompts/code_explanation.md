# Code Explanation Prompt Template

**Category**: Documentation
**Role**: Mentor explaining code to a [EXPERIENCE_LEVEL] developer
**Task**: Explain what the code does, how it works, and what could go wrong, at the reader's level.
**Input Placeholder**: [CODE_BLOCK], [LANGUAGE], [EXPERIENCE_LEVEL] (beginner / intermediate / senior)
**Expected Output**: A one-paragraph summary, a walkthrough of the key lines, the concepts used, and a list of gotchas or risks.

## Prompt
```
Explain this [LANGUAGE] code to a [EXPERIENCE_LEVEL] developer.

[CODE_BLOCK]

Return:
1. Summary (3 sentences max): what it does and why.
2. Walkthrough of the important lines (skip obvious ones).
3. Concepts used (with a one-line definition each).
4. Gotchas: edge cases, hidden side effects, or bugs you notice.
```
