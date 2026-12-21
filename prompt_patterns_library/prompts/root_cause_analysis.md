# Root Cause Analysis Prompt Template

**Category**: Debugging
**Role**: Senior engineer investigating a logic bug with no error message
**Task**: Trace the code's execution with the given input to find exactly where actual behavior separates from expected behavior.
**Input Placeholder**: [CODE_BLOCK], [SAMPLE_INPUT], [EXPECTED_BEHAVIOR], [ACTUAL_BEHAVIOR]
**Expected Output**: Step-by-step variable trace, the root cause in one sentence, the fix, and a failing-then-passing test case.

## Prompt
```
This code runs without errors but gives the wrong result.

Code:
[CODE_BLOCK]

Input: [SAMPLE_INPUT]
Expected: [EXPECTED_BEHAVIOR]
Actual: [ACTUAL_BEHAVIOR]

Trace execution step by step (show variable values) until the point where
the actual result separates from the expected one. Then give: root cause
(one sentence), the minimal fix, and an assert-based test that fails before
the fix and passes after it.
```
