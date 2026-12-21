# Prompt Patterns Library

## Introduction
A reusable library of prompt templates for everyday software work. Each template turns a vague request ("fix this", "write tests") into a structured prompt with a **role**, a **task**, **placeholders** for your input, and a fixed **output format**. That makes AI answers consistent, complete, and easy to check. Templates were tested on real code, and every checkable AI output was run to verify it. See [Example Usage](#example-usage).

**How to use a template**
1. Open the template for your situation (see the lists below).
2. Copy the block under **Prompt**.
3. Replace every `[PLACEHOLDER]` with your own code, error, or context.
4. Send it to your AI assistant, then **verify** the output (run it, test it) before trusting it.

## Categories Overview
| Category | What it helps with | Templates |
|----------|--------------------|-----------|
| Code Quality | Cleaner, more consistent, safer code before it is merged | 3 |
| Debugging | Understanding errors, wrong results and slow code | 3 |
| Documentation | Docstrings, READMEs, and explaining unfamiliar code | 3 |
| Testing | Test files, edge cases and fixture data | 3 |

All 12 use cases (goal, input, output) are described in [prompt_use_cases.md](./prompt_use_cases.md).

## Templates by Category

### Code Quality
- Code Quality → [Refactoring](./prompts/refactoring.md): improve readability/performance without changing behavior
- Code Quality → [Style Enforcement](./prompts/style_enforcement.md): rewrite code to follow a style guide (PEP 8, Betty, Airbnb)
- Code Quality → [Code Review](./prompts/code_review.md): find bugs and risks, grouped by severity, with a verdict

### Debugging
- Debugging → [Error Explanation](./prompts/error_explanation.md): explain an error or stack trace and fix it
- Debugging → [Root Cause Analysis](./prompts/root_cause_analysis.md): trace a logic bug with no error message
- Debugging → [Performance Diagnosis](./prompts/performance_diagnosis.md): find the bottleneck, Big-O before and after

### Documentation
- Documentation → [Docstring Generation](./prompts/docstring_generation.md): accurate docstrings for what the code really does
- Documentation → [README Generation](./prompts/readme_generation.md): a README from facts only, with [TODO] for gaps
- Documentation → [Code Explanation](./prompts/code_explanation.md): explain code at the reader's level

### Testing
- Testing → [Unit Test Generation](./prompts/unit_test_generation.md): a runnable test file covering normal, edge and error cases
- Testing → [Edge Case Discovery](./prompts/edge_case_discovery.md): a table of inputs that break the code and how to fix them
- Testing → [Test Data Generation](./prompts/test_data_generation.md): realistic fixtures with some invalid records on purpose

## Example Usage
See [prompt_examples.md](./prompts/prompt_examples.md) for 7 tested prompts. Each shows the filled prompt, the input, the AI output, how it was verified, and feedback.

Quick example, from [Error Explanation](./prompts/error_explanation.md):
```
This Python 3.13 code throws an error. Identify and explain the issue and how to fix it.
Error / stack trace:
KeyError: 'the'  (line 9: counts[word] += 1)
Code: [paste code]
Answer in this order: meaning of the error, line at fault, root cause,
corrected code, one tip to prevent it. Also mention any OTHER error the code
will hit after this one is fixed.
```
The last line made the AI also find a `ValueError` on empty input that a generic prompt missed.

## Project Files
| File | Purpose |
|------|---------|
| [prompt_use_cases.md](./prompt_use_cases.md) | 12 use cases in 4 categories |
| [prompts/](./prompts/) | 12 templates, one per use case |
| [prompts/prompt_examples.md](./prompts/prompt_examples.md) | 7 tested examples with verification |
| [reflection.md](./reflection.md) | Lessons learned about prompt design |
