# Bug Descriptions

Six buggy snippets in Python, JavaScript and C. Together they cover syntax errors, logic errors, runtime exceptions, off-by-one / loop bugs, and misuse of data types and libraries.

## Bug 1 – bug1.py
**Intended Behavior**: Binary search. Return the index of `target` in a sorted list, or `-1` if it is not there.
**Issue Type**: Off-by-one / loop logic error.
**Notes**: The loop condition `while low < high` stops one step early. When the search narrows to a single element (`low == high`), it never checks it. Every lookup in the demo returns `-1`, even for values that are in the list, including a one-element list.

## Bug 2 – bug2.js
**Intended Behavior**: Return the three highest scores, highest first, and leave the input array unchanged.
**Issue Type**: Misuse of data types / library (`Array.prototype.sort`).
**Notes**: With no comparator, `sort()` compares numbers as strings (`"1000" < "25" < "5"`), so the output is `[9, 80, 5]`. `sort()` and `reverse()` also work in place, so the caller's `scores` array gets reordered.

## Bug 3 – bug3.py
**Intended Behavior**: Count how often each word appears in a text (case-insensitive, punctuation stripped), and return the most common word.
**Issue Type**: Runtime exception (`KeyError`).
**Notes**: `counts[word] += 1` reads a key that doesn't exist yet the first time each word appears. It crashes with `KeyError: 'the'`. A second runtime error is hidden behind the first: `most_common("")` calls `max()` on an empty dict.

## Bug 4 – bug4.js
**Intended Behavior**: Fetch the price of every cart item from an async API and return the total (`$7.50`).
**Issue Type**: Misuse of a library / async API.
**Notes**: `forEach` ignores the promises its `async` callback returns. `cartTotal` returns `total` before any `await` finishes, so it prints `Total: $0.00`. No error is thrown, so the bug is silent.

## Bug 5 – bug5.c
**Intended Behavior**: Reverse a string in place (`"Holberton"` becomes `"notrebloH"`).
**Issue Type**: Syntax error.
**Notes**: There is a missing `;` after `len = strlen(s)` and a missing `)` in the `for` header. The file doesn't compile with `gcc -Wall -Werror -Wextra -pedantic -std=gnu89`. The cascade of "unused variable" errors is a side effect of the parse failure, not a separate bug.

## Bug 6 – bug6.py
**Intended Behavior**: `create_task()` returns a new task with its own empty tag list unless tags are passed in.
**Issue Type**: Logical error (mutable default argument).
**Notes**: `tags=[]` is evaluated once, when the function is defined, so every task created without tags shares the same list. Tagging `t1` as `"urgent"` also tags `t2`.
