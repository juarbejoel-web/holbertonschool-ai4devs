# Prompt Log – Pocket Ledger Mockups

**Tool used**: Claude (AI assistant). For each iteration it generated the screens as HTML/CSS, which were rendered to PNG with headless Chrome at 390×844 (2× scale). Uizard and Figma were not used. Each prompt was based on a review of the previous version's actual screenshots. Contrast numbers come from the WCAG formula, calculated from the hex colors.

## Iteration 1 → `mockups_v1/`
**Prompt**: "Create 3 mobile screens for the expense tracker described in `ui_concept.md`: Dashboard (month total, budget progress, spending by category, recent transactions, floating + button), Add Expense (amount keypad, category icon grid, date, payment method, note, business toggle, Save), and History (search, filter chips, transactions grouped by day, swipe-to-delete). Clean light theme with one teal accent, bottom tab bar."
**Change**: Produced all 3 screens with a consistent style. Teal gradient summary card, donut chart with legend, emoji category icons, and a swipe-to-delete row shown open.
**Notes on effectiveness**: Good structure on the first try, because the concept file described every screen. Problems found on review:
- The donut chart shows *how much* was spent per category but **not which category is over budget**, which is the reason a budget app exists.
- The swiped History row cut off "El Jibarito" and the card icon, so it read like a rendering bug.
- The "Person" filter chip was clipped at the screen edge.
- One tab icon (Budgets) didn't render and had to be replaced.
- Gray secondary text was **3.07:1**, failing WCAG AA (4.5:1). The prompt never mentioned accessibility, so the AI didn't consider it.
**Next step**: Restructure around budget status (layout and hierarchy). Keep the colors for now so the contrast fix in v3 can be measured on its own.

## Iteration 2 → `mockups_v2/`
**Prompt**: "Revise v1 for layout and hierarchy. Dashboard: replace the donut with one progress bar per category showing spent / budget, highlight any category over budget, add a short alert under the total, and make the month switchable with ‹ ›. Add Expense: show the selected category under the amount, add one-tap Recent places, replace the date row with Today / Yesterday / Pick buttons, make the note look like a placeholder, and put the amount in the Save button. History: remove the cut-off swipe row, wrap filter chips with a 'Clear all', show the filtered total as a summary card with budget status, and show an Undo toast after deleting. Keep the v1 colors."
**Change**: The Dashboard now answers "am I on budget?" at a glance: Food & dining is red and 100% full, with an alert saying it's $39 over. The total card switched from a gradient to white with the remaining amount in teal. Add Expense got a Recent row and date buttons. History got the summary card and an Undo toast.
**Notes on effectiveness**: The most effective prompt of the three, because each instruction named a **specific problem and a specific fix**. Reviewing the screenshot found a **new layout bug the AI introduced**: on Add Expense, the keypad (positioned at the bottom) **covered the "Business expense" row**. Adding features to a full screen with no space budget broke it. Also, the Recent chips were cut off ("Ca…") with no sign the row scrolls.
**Next step**: Fix the overlap without making the screen scroll, and do the accessibility pass that was postponed.

## Iteration 3 → `mockups_v3/`
**Prompt**: "Revise v2 for usability and accessibility. All text must meet WCAG AA 4.5:1: replace gray #8A94A1 / #6B7785 with #5B6573, teal #0F9D8A with #0B7A6B, red #E5484D with #C9302C. Over-budget status must not depend on color alone: add a ⚠ icon and the word 'Over'. Fix the Add Expense overlap with progressive disclosure: collapse payment method, note and business toggle into one 'More details ›' row. Keypad keys at least 44 px tall. Add a fade on the Recent row so it reads as scrollable. Label 'Cancel' as text, not just ✕. The Undo toast should name the deleted item. Increase small text (tab labels 11→12 px, metadata 12→13 px)."
**Change**: Every text contrast now passes AA (5.24–15.65:1). The keypad overlap is gone, and the layout fits 844 px without scrolling. The over-budget state uses icon + text. Dashboard "Recent" was cut to one row so it no longer hides behind the tab bar.
**Notes on effectiveness**: Giving **exact hex values and pixel sizes** worked better than "improve accessibility" would have: the result could be checked with a calculation. But checking v3 found two problems the prompt didn't prevent:
- The "Over · $589" label rendered **gray instead of red**, because a parent style overrode it.
- The category bars fail the 3:1 non-text contrast rule (yellow **1.47:1**). The prompt covered *text* contrast only, so the bars were never fixed.
Both are recorded in `ui_evaluation.md` as v4 fixes.

## Summary
| Iteration | Focus | What improved | New problem introduced |
|-----------|-------|---------------|------------------------|
| v1 | First draft from the concept | Full 3-screen structure | — (accessibility not prompted) |
| v2 | Layout & hierarchy | Budget status visible, faster entry, Undo | Keypad overlapped the form |
| v3 | Usability & accessibility | AA text contrast, overlap fixed, icon + text status | Gray "Over" label; bars below 3:1 |

**Main lesson**: Every iteration fixed what the prompt named and nothing more, and twice it introduced a new problem. Reviewing the actual rendered screenshot after every iteration was the step that found them.
