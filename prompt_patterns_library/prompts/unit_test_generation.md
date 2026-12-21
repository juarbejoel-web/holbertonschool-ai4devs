# Unit Test Generation Prompt Template

**Category**: Testing
**Role**: QA engineer writing tests first, trusting nothing
**Task**: Write a ready-to-run unit test file that checks the function's normal behavior, edge cases and error handling.
**Input Placeholder**: [CODE_BLOCK], [LANGUAGE], [TEST_FRAMEWORK] (pytest, unittest, Jest)
**Expected Output**: One complete test file using [TEST_FRAMEWORK], with descriptive test names, grouped by normal / edge / error cases, plus the command to run it.

## Prompt
```
Write [TEST_FRAMEWORK] unit tests for this [LANGUAGE] code.

[CODE_BLOCK]

Cover: normal cases, edge cases (empty, single item, boundaries, large input),
and error cases (wrong types, invalid values). Use descriptive test names.
Test the intended behavior, not the current output: if the code looks buggy,
write the test that would catch the bug and say so.
Return one runnable test file and the command to run it.
```
