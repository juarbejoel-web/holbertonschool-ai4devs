# Prompting a Debug Assistant

Using an AI assistant to diagnose, fix and document bugs, and judging how far its fixes can be trusted.

| Task | File(s) |
|------|---------|
| 0. Buggy snippets | `bug_snippets/bug1.py` … `bug6.py`, `bug_snippets/bug_descriptions.md` |
| 1. AI debugging | `bug_snippets/ai_debug_log.md` |
| 2. Validate fixes | `bug_fixes/bug1_fixed.py` … `bug6_fixed.py`, `bug_fixes/fix_validation.md` |
| 3. Bug reports | `bug_reports.md` |
| 4. Reflection | `reflection.md` |

| # | Language | Bug type |
|---|----------|----------|
| 1 | Python | Off-by-one loop (binary search) |
| 2 | JavaScript | Data type / library misuse (`sort`) |
| 3 | Python | Runtime exception (`KeyError`) |
| 4 | JavaScript | Async API misuse (`forEach` + `await`) |
| 5 | C | Syntax errors |
| 6 | Python | Logic error (mutable default argument) |
