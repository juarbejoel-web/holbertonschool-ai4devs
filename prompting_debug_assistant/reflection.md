# Reflection on AI-Assisted Debugging

## Introduction
I wrote six buggy snippets in Python, JavaScript and C, covering a syntax error, an off-by-one loop, a runtime exception, a logic error, and two misused APIs. I gave each one to an AI assistant with the same prompt plus whatever evidence I had: output, a stack trace or compiler errors. Then I tested every suggested fix with assertions before accepting it.

## AI Strengths
The AI was fastest and most accurate when the bug matches a well-known pattern. The C syntax error (bug 5) took seconds. It also explained that three of gcc's five errors were side effects of the parse failure, which saves a beginner from chasing ghosts. The mutable default argument (bug 6), the string sort (bug 2) and `async` inside `forEach` (bug 4) are classic pitfalls, and the AI named each one immediately. Its best answers explained *why*, like walking through the binary search indices until `low == high == 3`. It even found bug 4, which gave no error at all, only a wrong `$0.00`.

## AI Weaknesses
The AI answers the question you ask, not the one you should have asked. For bug 3 I pasted a `KeyError` trace, and the fix removed exactly that error. It didn't mention that `most_common("")` would crash next with a `ValueError`, or that a lone `"!"` would produce an empty-string key. For bug 6, its first suggestion (a `None` sentinel) was correct for the shared-default bug but still let a caller's list be modified behind their back. A sentence like "the fix works" from the AI is a guess until a test confirms it. Two of six bugs needed changes beyond the AI's main suggestion.

## Human Role
Human judgment mattered in three places. First, **choosing what to test**. Empty input, a single element, and the caller's own data are things you have to try on purpose, and they exposed both incomplete fixes. Second, **choosing between alternatives**. For bug 4, both fixes were correct, but timing showed `Promise.all` took 50 ms against 151 ms for the sequential loop. For bug 2, `toSorted` is cleaner but breaks on Node versions below 20. Those choices depend on context the AI didn't have. Third, **giving the AI the right evidence**. Including the stack trace made the diagnosis precise, but it also narrowed the answer to that trace.

## Conclusion
Overall, AI made debugging faster. Diagnosis went from minutes to seconds on every bug, and the explanations were good enough to learn from. But it moves the work around rather than removing it: the time saved on diagnosis has to go into verification. My working rule now is to treat an AI fix as a hypothesis, write the edge-case test before accepting it, and ask a follow-up question ("what other inputs could break this?"). The AI is a strong pair programmer for spotting patterns, but deciding that code is correct is still the human's job.
