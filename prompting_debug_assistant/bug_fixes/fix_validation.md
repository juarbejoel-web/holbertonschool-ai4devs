# Fix Validation

Every fixed file in this folder runs its own assertions. All tests below pass. The outputs are copied from real runs (Python 3.13, Node 22, gcc 13.3).

```bash
python3 bug1_fixed.py && node bug2_fixed.js && python3 bug3_fixed.py
node bug4_fixed.js
gcc -Wall -Werror -Wextra -pedantic -std=gnu89 bug5_fixed.c -o bug5 && ./bug5
python3 bug6_fixed.py
```

## Bug 1 – bug1_fixed.py
- **Input**: [1,3,5,7,9,11], target=7 — **Expected Output**: 3 — **Actual Output**: 3 ✅
- **Input**: [1,3,5,7,9,11], target=11 — **Expected Output**: 5 — **Actual Output**: 5 ✅
- **Input**: [1,3,5,7,9,11], target=1 — **Expected Output**: 0 — **Actual Output**: 0 ✅
- **Input**: [4], target=4 — **Expected Output**: 0 — **Actual Output**: 0 ✅
- **Input**: [1,3,5,7,9,11], target=2 — **Expected Output**: -1 — **Actual Output**: -1 ✅
- **Input**: [], target=5 — **Expected Output**: -1 — **Actual Output**: -1 ✅
- **Alternative fix (`bisect`)**: same cases, all ✅
- **Manual tweaks**: None.

## Bug 2 – bug2_fixed.js
- **Input**: [5,100,25,9,80,1000] — **Expected Output**: [1000,100,80] — **Actual Output**: [1000,100,80] ✅
- **Input array after call** — **Expected Output**: unchanged — **Actual Output**: [5,100,25,9,80,1000] ✅
- **Input**: [3,1] — **Expected Output**: [3,1] — **Actual Output**: [3,1] ✅
- **Input**: [] — **Expected Output**: [] — **Actual Output**: [] ✅
- **Input**: [-1,-10,2] — **Expected Output**: [2,-1,-10] — **Actual Output**: [2,-1,-10] ✅
- **Alternative fix (`toSorted`)**: same cases, all ✅ (Node 20+)
- **Manual tweaks**: None.

## Bug 3 – bug3_fixed.py
- **Input**: "The cat sat. The cat ran! A dog sat." — **Expected Output**: {the:2, cat:2, sat:2, ran:1, a:1, dog:1} — **Actual Output**: {the:2, cat:2, sat:2, ran:1, a:1, dog:1} ✅
- **Input**: `most_common(sample)` — **Expected Output**: "the" — **Actual Output**: "the" ✅
- **Input**: `most_common("")` — **Expected Output**: None — **Actual Output**: None ✅
- **Input**: "Hi ! hi" — **Expected Output**: {hi:2} — **Actual Output**: {hi:2} ✅
- **Alternative fix (`Counter`)**: sample text ✅
- **Manual tweaks**: Yes, two. See the notes below.

## Bug 4 – bug4_fixed.js
- **Input**: ["apple","bread","milk"] — **Expected Output**: $7.50 — **Actual Output**: $7.50 ✅
- **Input**: [] — **Expected Output**: 0 — **Actual Output**: 0 ✅
- **Input**: ["apple","caviar"] — **Expected Output**: rejects "Unknown item" — **Actual Output**: rejects "Unknown item" ✅
- **Alternative fix (`for...of`)**: same cases, all ✅. About 3× slower because the requests run one after another.
- **Manual tweaks**: The mock API now rejects unknown items, so the error case can be tested.

## Bug 5 – bug5_fixed.c
- **Compile** with `-Wall -Werror -Wextra -pedantic -std=gnu89` — **Expected Output**: no errors — **Actual Output**: no errors ✅
- **Input**: "Holberton" — **Expected Output**: notrebloH — **Actual Output**: notrebloH ✅
- **Input**: "abcd" — **Expected Output**: dcba — **Actual Output**: dcba ✅
- **Input**: "a" — **Expected Output**: a — **Actual Output**: a ✅
- **Input**: "" — **Expected Output**: "" — **Actual Output**: "" ✅
- **Manual tweaks**: None.

## Bug 6 – bug6_fixed.py
- **Input**: `create_task("Buy milk")` after tagging another task — **Expected Output**: tags [] — **Actual Output**: [] ✅
- **Input**: `add_tag(create_task("Write report"), "urgent")` — **Expected Output**: tags ["urgent"] — **Actual Output**: ["urgent"] ✅
- **Input**: `create_task("Clean", shared)` + `add_tag` — **Expected Output**: `shared` stays ["home"] — **Actual Output**: ["home"] ✅
- **Manual tweaks**: Used the AI's alternative fix (copy the list). See the notes below.

## Notes on Manual Tweaks
- **Bug 3**: The AI's fix (`counts.get(word, 0) + 1`) removed the `KeyError`. Edge-case tests then showed that empty input and punctuation-only tokens also needed handling. Added `if not word: continue` and a guard for an empty dict in `most_common`. The final file passes every test above.
- **Bug 6**: The AI suggested a `None` sentinel first and a list copy as an alternative. Testing both showed the copy also protects a list the caller passes in, so `list(tags)` was used. The final file passes every test above.

## Summary
| Bug | Runs | All tests pass | Manual tweaks |
|-----|------|----------------|---------------|
| 1 | ✅ | ✅ | None |
| 2 | ✅ | ✅ | None |
| 3 | ✅ | ✅ | Edge-case guards |
| 4 | ✅ | ✅ | Error-path test |
| 5 | ✅ | ✅ | None |
| 6 | ✅ | ✅ | Chose the AI's alternative fix |
