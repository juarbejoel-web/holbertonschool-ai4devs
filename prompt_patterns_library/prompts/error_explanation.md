# Error Explanation Prompt Template

**Category**: Debugging
**Role**: Patient debugging mentor
**Task**: Explain what the error means, which line causes it, why it happens, and how to fix it.
**Input Placeholder**: [ERROR_MESSAGE_OR_STACK_TRACE], [CODE_BLOCK], [LANGUAGE_AND_VERSION]
**Expected Output**: 1) plain-language meaning, 2) the line at fault, 3) root cause, 4) corrected code, 5) how to avoid it next time.

## Prompt
```
This [LANGUAGE_AND_VERSION] code throws an error. Identify and explain the issue
and how to fix it.

Error / stack trace:
[ERROR_MESSAGE_OR_STACK_TRACE]

Code:
[CODE_BLOCK]

Answer in this order: meaning of the error, line at fault, root cause,
corrected code, one tip to prevent it. Also mention any OTHER error the code
will hit after this one is fixed.
```
