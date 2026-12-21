# Prompt Testing Examples

7 templates from this library, tested on real code (some inputs are the bugs from the `prompting_debug_assistant` project). Each example shows the filled prompt, the input, the AI output (Claude), and feedback. **Every output that made a checkable claim was run to verify it.** The verification results are shown under each example.

| # | Template | Result |
|---|----------|--------|
| 1 | Refactoring | ✅ Correct, verified equivalent |
| 2 | Error Explanation | ✅ Correct, and it found the next error too |
| 3 | Root Cause Analysis | ✅ Correct, test fails before the fix and passes after |
| 4 | Unit Test Generation | ✅ 14/14 tests pass |
| 5 | Edge Case Discovery | ✅ Found a real money bug |
| 6 | Docstring Generation | ✅ Described real behavior, not the function name |
| 7 | Code Review | ⚠️ Partly successful: the template pushed for findings on correct code |

---

## Example 1 – Refactoring Prompt
**Template**: [refactoring.md](./refactoring.md)
**Prompt** (placeholders filled):
```
You are a senior Python developer. Refactor the code below for readability
and performance. Do NOT change its inputs, outputs or side effects.
Constraints: keep it a single function, no external libraries.
[CODE_BLOCK]
Return: 1. refactored code with inline comments, 2. each change -> why,
3. any behavior you were unsure about preserving.
```
**Input**:
```python
def p(l):
    r=[]
    for i in range(len(l)):
        if l[i]%2==0:
            if l[i]>0:
                r.append(l[i]*l[i])
    return r
```
**AI Output**:
```python
def square_positive_evens(numbers):
    """Return the squares of the positive even numbers in `numbers`, in order."""
    # One comprehension replaces the index loop and the nested ifs
    return [n * n for n in numbers if n > 0 and n % 2 == 0]
```
- `p`/`l`/`r` → descriptive names, because the purpose is clear without reading the body.
- `range(len(l))` + indexing → direct iteration, which is idiomatic and avoids repeated `l[i]` lookups.
- Nested `if`s → one condition joined with `and`. The checks are now ordered cheapest-first: `n > 0` fails fast for negatives.
- **Unsure**: renaming `p` breaks callers. Keep `p = square_positive_evens` as an alias if it is imported elsewhere.

**Verification**: Compared old and new on 2,000 random lists (values -50..50, length 0–20). Outputs were identical every time.
**Feedback**: Excellent. The "unsure about preserving" line made the AI flag the rename risk, which a plain "refactor this" prompt usually misses. Small issue: the constraint said "single function", but it renamed the function without asking first.

---

## Example 2 – Error Explanation Prompt
**Template**: [error_explanation.md](./error_explanation.md)
**Prompt** (placeholders filled):
```
This Python 3.13 code throws an error. Identify and explain the issue and how to fix it.
Error / stack trace:
  File "bug3.py", line 9, in word_frequencies
    counts[word] += 1
KeyError: 'the'
Code: [bug3.py]
Answer in this order: meaning of the error, line at fault, root cause,
corrected code, one tip to prevent it. Also mention any OTHER error the code
will hit after this one is fixed.
```
**Input**: `prompting_debug_assistant/bug_snippets/bug3.py` (word counter + `most_common`).
**AI Output**:
1. **Meaning**: `KeyError` means a dict was read with a key it doesn't contain.
2. **Line at fault**: line 9, `counts[word] += 1`.
3. **Root cause**: `+=` reads `counts[word]` before writing it, and the first time a word appears there's nothing to read.
4. **Fix**: `counts[word] = counts.get(word, 0) + 1`
5. **Tip**: Use `dict.get`, `collections.Counter` or `defaultdict(int)` for counting.
6. **Next error**: After the fix, `most_common("")` calls `max()` on an empty dict and raises `ValueError: max() iterable argument is empty`. Add `if not counts: return None`. A lone punctuation token such as `"!"` also becomes an empty-string key, so skip words that are empty after `strip`.

**Verification**: Ran `max({}, key=...)` and got `ValueError: max() iterable argument is empty`. The prediction was correct.
**Feedback**: This is the clearest proof that the template works. In the earlier project, the generic prompt fixed only the `KeyError` and missed both follow-up bugs. Adding one line, "mention any OTHER error", made the AI find both. The fixed answer order also made the response easy to scan.

---

## Example 3 – Root Cause Analysis Prompt
**Template**: [root_cause_analysis.md](./root_cause_analysis.md)
**Prompt** (placeholders filled):
```
This code runs without errors but gives the wrong result.
Code: [bug4.js]
Input: cartTotal(["apple", "bread", "milk"])
Expected: Total: $7.50
Actual: Total: $0.00
Trace execution step by step (show variable values) until the point where
the actual result separates from the expected one. Then give: root cause
(one sentence), the minimal fix, and an assert-based test that fails before
the fix and passes after it.
```
**Input**: `prompting_debug_assistant/bug_snippets/bug4.js`
**AI Output**:
| Step | What runs | `total` |
|------|-----------|---------|
| 1 | `let total = 0` | 0 |
| 2 | `forEach` calls callback("apple") → hits `await`, returns a pending promise | 0 |
| 3 | Same for "bread" and "milk": 3 pending promises, all thrown away by `forEach` | 0 |
| 4 | `return total`. **This is where actual and expected separate.** | 0 → returned |
| 5 | ~50 ms later the awaits resume: 1.25, 4.75, 7.5, but nobody reads it | 7.5 (too late) |

- **Root cause**: `forEach` doesn't wait for promises, so the function returns before any price arrives.
- **Minimal fix**: `const prices = await Promise.all(items.map(fetchPrice)); return prices.reduce((s, p) => s + p, 0);`
- **Test**:
```js
assert.strictEqual(await cartTotal(["apple", "bread", "milk"]), 7.5);
```
**Verification**: Ran the test against both versions. Buggy version: `AssertionError: Expected values to be strictly equal` ❌. Fixed version: passes ✅. The test behaves exactly as the template asked.
**Feedback**: Very strong. Requiring a variable trace turned "it's an async issue" into an exact location (step 4), which makes the explanation teachable. The fail-then-pass test requirement is the most valuable line in the template.

---

## Example 4 – Unit Test Generation Prompt
**Template**: [unit_test_generation.md](./unit_test_generation.md)
**Prompt** (placeholders filled):
```
Write pytest unit tests for this Python code.
[binary_search from bug1_fixed.py]
Cover: normal cases, edge cases (empty, single item, boundaries, large input),
and error cases (wrong types, invalid values). Use descriptive test names.
Test the intended behavior, not the current output: if the code looks buggy,
write the test that would catch the bug and say so.
Return one runnable test file and the command to run it.
```
**Input**: `binary_search(arr, target)` from `prompting_debug_assistant/bug_fixes/bug1_fixed.py`
**AI Output** (abridged; 14 tests in 3 classes):
```python
class TestNormalCases:
    def test_finds_first_element(self):
        assert binary_search([1, 3, 5, 7, 9], 1) == 0
    def test_finds_last_element(self):
        assert binary_search([1, 3, 5, 7, 9], 9) == 4
    # ... middle element, even-length list

class TestEdgeCases:
    def test_single_element_found(self):
        assert binary_search([4], 4) == 0
    def test_duplicates_returns_a_matching_index(self):
        arr = [1, 2, 2, 2, 3]
        assert arr[binary_search(arr, 2)] == 2
    def test_large_input(self):
        arr = list(range(0, 2_000_000, 2))
        assert binary_search(arr, 1_999_998) == len(arr) - 1
    # ... empty list, not found, below/above range, negatives

class TestErrorCases:
    def test_incomparable_types_raise_type_error(self):
        with pytest.raises(TypeError):
            binary_search([1, 2, 3], "2")
    # ... None list
```
Run with: `python3 -m pytest -q test_binsearch.py`

**Verification**: `14 passed in 0.04s`. As a check, the same file was run against the **original buggy** `bug1.py`, and **3 of 14 failed** (`test_finds_last_element`, `test_single_element_found`, `test_large_input`). The suite catches the off-by-one bug.
**Feedback**: Strong and runnable on the first try. The duplicate test is smart: it checks *a* valid index instead of assuming which one, which avoids a brittle test. One weakness: it didn't test unsorted input, which is the function's real precondition. The template should ask the AI to "test or document preconditions".

---

## Example 5 – Edge Case Discovery Prompt
**Template**: [edge_case_discovery.md](./edge_case_discovery.md)
**Prompt** (placeholders filled):
```
Try to break this Python function.
Contract: total >= 0 (USD), people is a positive int, tip_pct 0-100.
Shares must add up EXACTLY to total + tip, in cents.
[CODE_BLOCK]
Return a table: | Edge case | Input | Expected | What the code does now | Handled? |
Then give the code changes for every row marked "No".
```
**Input**:
```python
def split_bill(total, people, tip_pct=18):
    """Split a restaurant bill evenly, including tip."""
    with_tip = total * (1 + tip_pct / 100)
    share = round(with_tip / people, 2)
    return [share] * people
```
**AI Output**:
| Edge case | Input | Expected | What the code does now | Handled? |
|-----------|-------|----------|------------------------|----------|
| Even split | (100, 4) | 4 × 29.50 | [29.5, 29.5, 29.5, 29.5] | Yes |
| Uneven split | (100, 3) | shares sum to 118.00 | 3 × 39.33 = **117.99** (1 cent lost) | **No** |
| Zero people | (100, 0) | ValueError | `ZeroDivisionError` | **No** |
| Negative people | (100, -2) | ValueError | returns `[]` silently | **No** |
| Non-int people | (100, 2.5) | ValueError | `TypeError` (confusing message) | **No** |
| Negative total | (-50, 2) | ValueError | [-29.5, -29.5] | **No** |
| No tip | (80, 2, 0) | 2 × 40.00 | [40.0, 40.0] | Yes |
| String total | ("100", 2) | TypeError | TypeError | Yes (accidentally) |

**Fix**: Work in integer cents and give the leftover cents to the first shares:
```python
cents = round(total * (100 + tip_pct))      # total*100 * (1 + tip/100)
base, extra = divmod(cents, people)
return [(base + (1 if i < extra else 0)) / 100 for i in range(people)]
```
plus input validation that raises `ValueError` for `people < 1`, non-int `people`, negative `total`, or `tip_pct` outside 0–100.

**Verification**: Ran every input. The real behavior matched the "What the code does now" column on all 8 rows, including 117.99 and the silent `[]`.
**Feedback**: The best result in the library. The obvious test (100 ÷ 4) passes, so a basic test suite would never find the **lost cent**, and this is money code. Putting "add up EXACTLY" in the contract is what led the AI to it. Lesson: the contract placeholder matters more than the code itself.

---

## Example 6 – Docstring Generation Prompt
**Template**: [docstring_generation.md](./docstring_generation.md)
**Prompt** (placeholders filled):
```
Add Google-style docstrings to every function and class in this Python
code. Describe what the code ACTUALLY does, not what its name suggests.
If the behavior looks like a bug, note it in the docstring instead of hiding it.
Do not change any code.
[CODE_BLOCK]
```
**Input**:
```python
def remove_duplicates(items):
    return list(set(items))
```
**AI Output**:
```python
def remove_duplicates(items):
    """Return a new list with duplicate values removed.

    Args:
        items: An iterable of hashable values.

    Returns:
        list: The unique values. Note: order is NOT preserved, because a set
        is used, so the result may not match the input order.

    Raises:
        TypeError: If any item is unhashable (e.g. a list or dict).

    Warning:
        If callers expect order to be kept, use list(dict.fromkeys(items)).
    """
    return list(set(items))
```
**Verification**: `remove_duplicates([[1], [1]])` gave `TypeError: unhashable type: 'list'`, which confirms the Raises section.
**Feedback**: Successful. Without the "ACTUALLY does" line, docstring prompts usually just restate the name ("Removes duplicates from a list"). That hides the order bug and the TypeError. The docstring became a bug report without changing any code, which is exactly what the template asked for.

---

## Example 7 – Code Review Prompt (partly successful)
**Template**: [code_review.md](./code_review.md)
**Prompt** (placeholders filled):
```
You are reviewing a pull request in C.
Purpose of the change: fix syntax errors in reverse_string.
[bug5_fixed.c]
Review it for: correctness, security, edge cases, readability, missing tests.
Group findings as Blocker, Should fix, Nit. For each: line, problem,
suggested fix. Do not praise; only list real issues. End with a verdict:
APPROVE or REQUEST CHANGES.
```
**Input**: `prompting_debug_assistant/bug_fixes/bug5_fixed.c`, which is **already correct** and compiles cleanly with `-Wall -Werror -Wextra -pedantic`.
**AI Output**:
- **Blocker**: none.
- **Should fix**: line 8, no `NULL` check. `reverse_string(NULL)` segfaults in `strlen`. Add `if (s == NULL) return;`.
- **Nit**: line 13, `strlen` returns `size_t` but is stored in `int`, which can truncate very long strings. Use `size_t len`.
- **Nit**: `main` tests are printed, not asserted. Compare with `strcmp` so a failure is detected.
- **Verdict**: REQUEST CHANGES (because of the NULL check).

**Verification**: The `size_t` nit is real: `gcc -Wconversion` warns `conversion from 'size_t' to 'int' may change value` on line 13. The NULL crash is real but depends on the contract.
**Feedback**: Only partly successful. Every finding is technically true, but the verdict is wrong for the purpose. The PR's goal was "fix syntax errors", it does that, and Holberton's `reverse_string` contract doesn't require NULL handling. "Do not praise; only list real issues" plus a two-option verdict **pushes the AI to find something** and blocks a correct change. **Template fix**: add the verdict option "APPROVE WITH COMMENTS" and the line "If there are no blockers, say so plainly; only raise issues that are relevant to [CHANGE_PURPOSE]."
