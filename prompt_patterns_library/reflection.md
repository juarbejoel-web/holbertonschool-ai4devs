# Reflection on Prompt Design

## Introduction
I built a library of 12 prompt templates in four categories (Code Quality, Debugging, Documentation, Testing), then tested 7 of them on real code. Several inputs were bugs from my earlier debugging project, so I could compare the templates against the generic "can you fix this?" prompt I used before. The rule for testing was simple: if the AI output made a claim I could check, I ran it.

## Easy vs Hard Prompt Types
**Debugging and testing prompts were the easiest to generalize.** They have objective inputs (code, a stack trace, an expected value) and objective outputs: the test passes or it doesn't. The Root Cause Analysis template worked on a JavaScript async bug without any changes, and the Unit Test template produced 14 tests that all passed on the first run.

**Review and style prompts were the hardest.** "Good code" depends on context the template can't see: the project's conventions, what the change is meant to do, and how strict the team is. My Code Review template asked for a verdict of APPROVE or REQUEST CHANGES and told the AI "do not praise; only list real issues." On code that was already correct, it still blocked the change over a missing NULL check that the task never required. Everything it found was true, but the verdict was wrong. Documentation prompts were in between: easy to fill in, but likely to repeat the function's name unless told not to.

## Key Elements
- **Role** set the level and the attitude. "Adversarial tester trying to break the code" produced a harsher, more useful edge-case table than a neutral role would have.
- **Placeholders** forced me to give the context I usually forget. `[EXPECTED_BEHAVIOR]` and `[ACTUAL_BEHAVIOR]` in the Root Cause template turned "it's wrong" into a precise question.
- **Fixed output format** made answers comparable and easy to check. Asking for "meaning, line, cause, fix, tip" in that order gave a consistent structure every time.
- **Tone** mattered less than I expected. Instructions about *what to look for* changed results far more than instructions about *how to sound*.

## Impact on Output
The strongest evidence came from a single line. In my debugging project, a generic prompt fixed a `KeyError` and stopped. The Error Explanation template added "Also mention any OTHER error the code will hit after this one is fixed." With the same bug, the AI then predicted the `ValueError` on empty input and the empty-string key problem. Running the code confirmed both.

The Edge Case template showed that **the contract placeholder matters more than the code**. Once I wrote "shares must add up EXACTLY to total + tip, in cents," the AI found that splitting $100 three ways loses a cent (117.99 instead of 118.00). A normal test like 100 ÷ 4 passes, so that bug would have survived a basic test suite, in money code.

The Docstring template's line "describe what the code ACTUALLY does, not what its name suggests" turned a docstring into a bug report. It documented that `remove_duplicates` loses the original order.

The unsuccessful example taught the most: **strict wording pushes the AI to over-deliver.** If a template demands issues, the AI will produce issues.

## Future Work
- **Add "no findings" exits** to review templates (e.g. "APPROVE WITH COMMENTS", or "if there are no blockers, say so").
- **Add a verification step to every template**: "give a command or test that proves your answer," so the output can be checked.
- **Version the templates** and keep a changelog of which edit fixed which failure, as with Code Review.
- **Test with more than one AI model.** My outputs came from one assistant, and a template that only works with one model isn't really reusable.
- **Ask for preconditions**: the Unit Test template missed unsorted input for binary search, because nothing asked for it.

The main lesson: a prompt template is a checklist for the AI. Each line should exist because, without it, something gets missed.
