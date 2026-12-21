# Fix Validation

Every output below is copied from a real run (Python 3.13, Node 22, gcc 13.3).
Each `*_fixed` file runs its own assertions. Run them with:

```bash
python3 bug1_fixed.py && node bug2_fixed.js && python3 bug3_fixed.py
node bug4_fixed.js
gcc -Wall -Werror -Wextra -pedantic -std=gnu89 bug5_fixed.c -o bug5 && ./bug5
python3 bug6_fixed.py
```

## Bug 1 – bug1_fixed.py
- **Input**: [1,3,5,7,9,11], target=7 — **Expected**: 3 — **Actual**: 3 ✅
- **Input**: [1,3,5,7,9,11], target=11 (last element) — **Expected**: 5 — **Actual**: 5 ✅
- **Input**: [1,3,5,7,9,11], target=1 (first element) — **Expected**: 0 — **Actual**: 0 ✅
- **Input**: [4], target=4 — **Expected**: 0 — **Actual**: 0 ✅
- **Input**: [1,3,5,7,9,11], target=2 — **Expected**: -1 — **Actual**: -1 ✅
- **Input**: [1,3,5,7,9,11], target=12 — **Expected**: -1 — **Actual**: -1 ✅
- **Input**: [], target=5 — **Expected**: -1 — **Actual**: -1 ✅
- **Alternative (`bisect`)**: same 7 cases, all ✅
- **Manual tweaks**: None.

## Bug 2 – bug2_fixed.js
- **Input**: [5,100,25,9,80,1000] — **Expected**: [1000,100,80] — **Actual**: [1000,100,80] ✅
- **Input not mutated** — **Expected**: [5,100,25,9,80,1000] — **Actual**: [5,100,25,9,80,1000] ✅
- **Input**: [3,1] (fewer than 3) — **Expected**: [3,1] — **Actual**: [3,1] ✅
- **Input**: [] — **Expected**: [] — **Actual**: [] ✅
- **Input**: [-1,-10,2] — **Expected**: [2,-1,-10] — **Actual**: [2,-1,-10] ✅
- **Alternative (`toSorted`)**: all 5 ✅ (needs Node 20+)
- **Manual tweaks**: None.

## Bug 3 – bug3_fixed.py
- **Input**: "The cat sat. The cat ran! A dog sat." — **Expected**: {the:2, cat:2, sat:2, ran:1, a:1, dog:1} — **Actual**: same ✅
- **Input**: `most_common(sample)` — **Expected**: "the" — **Actual**: "the" ✅
- **Input**: `most_common("")` — **Expected**: None — **Actual (AI fix only)**: `ValueError: max() iterable argument is empty` ❌ — **Actual (after manual tweak)**: None ✅
- **Input**: "Hi ! hi" — **Expected**: {hi:2} — **Actual (AI fix only)**: {'hi': 2, '': 1} ❌ — **Actual (after manual tweak)**: {hi:2} ✅
- **Alternative (`Counter`)**: sample text ✅
- **Manual tweaks**: Added `if not word: continue` and an empty-dict guard in `most_common`.

## Bug 4 – bug4_fixed.js
- **Input**: ["apple","bread","milk"] — **Expected**: $7.50 — **Actual**: $7.50 (50 ms) ✅
- **Input**: [] — **Expected**: 0 — **Actual**: 0 ✅
- **Input**: ["apple","caviar"] — **Expected**: rejects with "Unknown item" — **Actual**: rejects ✅
- **Alternative (`for...of`)**: all 3 ✅, but 151 ms (sequential) against 50 ms (parallel)
- **Manual tweaks**: Made `fetchPrice` reject on unknown items so the error path could be tested (the original resolved `undefined`, which would give `NaN`).

## Bug 5 – bug5_fixed.c
- **Compile**: `gcc -Wall -Werror -Wextra -pedantic -std=gnu89` — **Expected**: no errors — **Actual**: no errors ✅
- **Input**: "Holberton" — **Expected**: notrebloH — **Actual**: notrebloH ✅
- **Input**: "abcd" (even length) — **Expected**: dcba — **Actual**: dcba ✅
- **Input**: "a" — **Expected**: a — **Actual**: a ✅
- **Input**: "" — **Expected**: (empty) — **Actual**: [] ✅
- **Manual tweaks**: None. Extra test strings added to `main`.

## Bug 6 – bug6_fixed.py
- **Input**: t1 tagged "urgent", then t2 created — **Expected**: t2 tags = [] — **Actual**: [] ✅
- **Input**: t1 — **Expected**: tags = ["urgent"] — **Actual**: ["urgent"] ✅
- **Input**: `create_task("Clean", shared)` + `add_tag` — **Expected**: shared stays ["home"] — **Actual (sentinel fix only)**: ['home', 'weekend'] ❌ — **Actual (with copy)**: ["home"] ✅
- **Manual tweaks**: Chose the alternative `list(tags)` copy over the plain `None` sentinel.

## Summary
| Bug | Runs | Passes all tests | AI fix alone enough? |
|-----|------|------------------|----------------------|
| 1 | ✅ | ✅ | Yes |
| 2 | ✅ | ✅ | Yes |
| 3 | ✅ | ✅ | **No** — 2 edge cases fixed manually |
| 4 | ✅ | ✅ | Yes (error-path test added) |
| 5 | ✅ | ✅ | Yes |
| 6 | ✅ | ✅ | **No** — primary suggestion still aliased input |
