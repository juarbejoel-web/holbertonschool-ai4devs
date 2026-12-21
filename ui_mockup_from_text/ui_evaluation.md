# UI Evaluation – Pocket Ledger (mockups_v3)

Evaluation of the final version in [`mockups_v3/`](./mockups_v3/) (`dashboard.png`, `add_expense.png`, `history.png`). Contrast ratios were **calculated** with the WCAG 2.1 formula from the hex colors in the mockups; they are not estimates. AA targets: 4.5:1 for normal text, 3:1 for large text and non-text UI elements.

**Scale**: 1 = poor · 2 = weak · 3 = acceptable · 4 = good · 5 = excellent

| Heuristic | Score (1–5) | Notes |
|-----------|-------------|-------|
| **Visual hierarchy** | 5 | One clear focal point per screen: the month total (34 px), the amount being entered (50 px), and the filtered total ($589.20). The over-budget alert sits right under the total, so the most important information is read first. Secondary text is clearly lower in the hierarchy without being unreadable. |
| **Learnability & flow** | 4 | Adding an expense takes 3 taps for the common case: type an amount, pick a category, Save. "Today" is preselected and recent places are one tap. The Save button shows the amount ("Save $24.50"), so users know exactly what they're confirming. **Minus 1**: delete is swipe-only in the list, which users can't discover. The Undo toast recovers mistakes but doesn't teach the gesture. |
| **Accessibility – text contrast** | 4 | Fixed in v3: secondary text 3.07:1 → **5.91:1**, white on teal buttons 3.38:1 → **5.24:1**, red warning text 3.91:1 → **5.33:1**, alert text **5.98:1**, toast **15.65:1**. All text now passes AA. **Minus 1**: the "Over · $589" label in the category list renders gray instead of red, so the warning is weaker than intended (a styling bug, left for v4). |
| **Accessibility – color & non-text elements** | 3 | Over-budget status now uses an icon and text (⚠ "Over", "$39 over budget"), not color alone, so color-blind users still get it. **But** the progress bars fail the 3:1 non-text minimum against their track: yellow **1.47:1**, green **2.09:1**, blue **2.85:1** (red 4.67 and teal 4.59 pass). The amounts next to each bar carry the information, so nothing is lost, but the bars themselves are hard to see. |
| **Touch targets & ergonomics** | 4 | Keypad keys are at least 44 px tall, filter chips were enlarged in v3, and the main actions (Save, "+") are at the bottom within thumb reach. **Minus 1**: the month arrows (‹ ›) and the "✕" on filter chips look smaller than 44 px. |
| **Consistency** | 4 | Category colors and icons match on all three screens, teal always means "primary action", and red is used only for over budget. **Minus 1**: icons are emoji, so they will look different on iOS, Android and Windows. A single icon set would look more consistent. |
| **Error prevention & recovery** | 3 | Undo after delete names the item ("Takeout delivery" deleted). **Not shown**: what happens when the amount is $0 (Save should be disabled with a hint), and confirmation before export. These states aren't in the mockups, so they can't be verified. |

## Overall: **3.9 / 5** (27 / 35)

## Improvement Across Versions
| Issue | v1 | v2 | v3 |
|-------|----|----|----|
| Secondary text contrast | 3.07:1 ❌ | 3.07:1 ❌ | 5.91:1 ✅ |
| Primary button contrast | 3.38:1 ❌ | 3.38:1 ❌ | 5.24:1 ✅ |
| Can see which category is over budget | No (donut chart only) | Yes (bars + alert, color + text) | Yes, plus ⚠ icon |
| Add Expense layout | OK | **Keypad covered "Business expense" row** ❌ | Fixed with "More details ›" ✅ |
| Delete is recoverable | No | Undo toast | Undo toast that names the item |
| Swipe row cut off content (History) | Yes ❌ | Removed ✅ | ✅ |

## Recommended Fixes for v4
1. Make the bars at least 3:1 against the track (darker shades, or a darker track color).
2. Fix the gray "Over" label so it shows in red (#C9302C).
3. Add a visible delete option (long-press menu or a trash icon in edit mode) in addition to swipe.
4. Design the empty and error states: $0 amount, no expenses yet, export failed.
5. Replace emoji with one SVG icon set, and add a dark theme.
6. Test with a real screen reader. These are static images, so labels and focus order **can't be evaluated** from them.
