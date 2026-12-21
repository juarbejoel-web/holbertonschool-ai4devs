# Prompt Patterns Library

Reusable prompt templates for everyday coding work: code quality, debugging, documentation and testing.

- `prompt_use_cases.md` lists 4 categories and 12 use cases (goal, input, output)
- `prompts/` has one template per use case. Each one gives the role, task, input placeholders, expected output and a ready-to-paste prompt.

| Category | Templates |
|----------|-----------|
| Code Quality | `refactoring.md`, `style_enforcement.md`, `code_review.md` |
| Debugging | `error_explanation.md`, `root_cause_analysis.md`, `performance_diagnosis.md` |
| Documentation | `docstring_generation.md`, `readme_generation.md`, `code_explanation.md` |
| Testing | `unit_test_generation.md`, `edge_case_discovery.md`, `test_data_generation.md` |

Placeholders are written in `[UPPER_SNAKE_CASE]`. Replace them before you send the prompt.
