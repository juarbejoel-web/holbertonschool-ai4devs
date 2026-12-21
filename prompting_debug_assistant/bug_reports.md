# Bug Reports

Legend: **[AI]** = suggested by the AI assistant · **[Manual]** = added after testing.

## Bug Report – bug1.py
- **Summary**: Binary search returns `-1` for values that are in the list.
- **Root Cause**: The loop condition `low < high` doesn't match the inclusive bound `high = len(arr) - 1`. The last remaining candidate (`low == high`) is never checked.
- **Resolution**: **[AI]** `while low < high:` → `while low <= high:`. The `bisect` version was tested as an alternative.
- **Lesson Learned**: Pick one convention for each search range (inclusive `[low, high]` or half-open `[low, high)`) and make the loop condition match it. Always test the first element, the last element, and a one-element list.

## Bug Report – bug2.js
- **Summary**: Top-3 scores come back wrong (`[9, 80, 5]`) and the caller's array is reordered.
- **Root Cause**: `sort()` with no comparator compares numbers as strings. `sort()`/`reverse()` change the array in place.
- **Resolution**: **[AI]**
  ```js
  // before
  const sorted = scores.sort(); sorted.reverse(); return sorted.slice(0, 3);
  // after
  return [...scores].sort((a, b) => b - a).slice(0, 3);
  ```
- **Lesson Learned**: Never call `sort()` on numbers without a comparator. In JS, check whether an array method returns a new array or changes the existing one.

## Bug Report – bug3.py
- **Summary**: The word counter crashes with `KeyError`. After that is fixed, `most_common("")` crashes too.
- **Root Cause**: `counts[word] += 1` reads a key that doesn't exist yet. `max()` on an empty dict raises `ValueError`. Stripping punctuation from a lone `"!"` produces an empty-string key.
- **Resolution**: **[AI]** `counts[word] = counts.get(word, 0) + 1`. **[Manual]** `if not word: continue` and `if not counts: return None`.
- **Lesson Learned**: A stack trace points at the *first* failure, not the only one. The AI fixed exactly what the trace showed. Empty input had to be tested on purpose to find the rest.

## Bug Report – bug4.js
- **Summary**: Cart total is always `$0.00`, with no error.
- **Root Cause**: `forEach` ignores the promises its `async` callbacks return, so the function returns before any price comes back.
- **Resolution**: **[AI]** `await Promise.all(items.map(fetchPrice))` + `reduce`. `for...of` was tested as an alternative (correct but ~3× slower). **[Manual]** Made the mock API reject unknown items so failures don't turn into a silent `NaN`.
- **Lesson Learned**: `async` inside `forEach`, `filter` or `reduce` is almost always a bug. Bugs that fail without an error are the most dangerous ones, so check values, not just "it didn't crash".

## Bug Report – bug5.c
- **Summary**: The string-reverse program doesn't compile.
- **Root Cause**: A missing `;` (line 13) and a missing `)` (line 14). The "unused variable" errors are a side effect of the parse failure.
- **Resolution**: **[AI]** Added the two missing characters. **[Manual]** Added even, one-character and empty test strings.
- **Lesson Learned**: Read compiler errors from the top. Fix the first one and recompile before trusting the rest.

## Bug Report – bug6.py
- **Summary**: New tasks start with tags from earlier tasks.
- **Root Cause**: The mutable default `tags=[]` is created once and shared by every call.
- **Resolution**: **[AI]** Primary suggestion: `None` sentinel. Testing showed it still aliased a caller's list, so the AI's alternative, `list(tags) if tags is not None else []`, was chosen. **[Manual]** Picked the copying version and added the aliasing test.
- **Lesson Learned**: When the AI offers several fixes, the first one isn't automatically the best. Write the test that tells them apart.
