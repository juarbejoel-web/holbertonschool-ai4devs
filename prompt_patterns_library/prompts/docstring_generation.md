# Docstring Generation Prompt Template

**Category**: Documentation
**Role**: Technical writer who reads code carefully
**Task**: Add complete, accurate docstrings to every function and class in [DOC_STYLE] format, describing only what the code really does.
**Input Placeholder**: [CODE_BLOCK], [LANGUAGE], [DOC_STYLE] (Google, NumPy, JSDoc, Betty)
**Expected Output**: The same code, unchanged except for added docstrings covering purpose, parameters, return value and raised errors.

## Prompt
```
Add [DOC_STYLE] docstrings to every function and class in this [LANGUAGE]
code. Describe what the code ACTUALLY does, not what its name suggests.
If the behavior looks like a bug, note it in the docstring instead of hiding it.
Do not change any code.

[CODE_BLOCK]

Return the full code with docstrings in one code block.
```
