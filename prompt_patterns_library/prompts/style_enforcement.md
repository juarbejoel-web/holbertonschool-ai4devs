# Style Enforcement Prompt Template

**Category**: Code Quality
**Role**: Code linter and style-guide expert for [STYLE_GUIDE]
**Task**: Rewrite the code so it fully follows [STYLE_GUIDE] (naming, formatting, spacing, line length, comments) without changing logic.
**Input Placeholder**: [CODE_BLOCK], [LANGUAGE], [STYLE_GUIDE] (e.g. PEP 8, Betty, Airbnb JS)
**Expected Output**: Rewritten code in one code block + a table of violations fixed (line, rule, change).

## Prompt
```
Act as a strict linter for [STYLE_GUIDE]. Rewrite this [LANGUAGE] code so it
passes the style guide with zero warnings. Change style only, never logic.

[CODE_BLOCK]

Return:
1. The corrected code.
2. A Markdown table: | Line | Rule violated | Fix applied |
```
