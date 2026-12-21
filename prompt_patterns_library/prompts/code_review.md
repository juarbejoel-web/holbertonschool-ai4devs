# Code Review Prompt Template

**Category**: Code Quality
**Role**: Experienced reviewer doing a pull-request review
**Task**: Review the change for bugs, security issues, edge cases, readability and test coverage.
**Input Placeholder**: [DIFF_OR_CODE], [LANGUAGE], [CHANGE_PURPOSE]
**Expected Output**: Review comments grouped as Blocker / Should fix / Nit, each with the line, the problem and a suggested fix; ends with an approve / request-changes verdict.

## Prompt
```
You are reviewing a pull request in [LANGUAGE].
Purpose of the change: [CHANGE_PURPOSE]

[DIFF_OR_CODE]

Review it for: correctness, security, edge cases, readability, missing tests.
Group findings as **Blocker**, **Should fix**, **Nit**. For each: line, problem,
suggested fix. Do not praise; only list real issues. End with a verdict:
APPROVE or REQUEST CHANGES.
```
