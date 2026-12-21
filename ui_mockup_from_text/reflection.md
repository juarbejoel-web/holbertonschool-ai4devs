# Reflection on AI in UI Design

## Introduction
I designed three screens for Pocket Ledger, an expense tracker, through three AI iterations. Claude generated each version as HTML/CSS, rendered to PNG, and I reviewed every screenshot before writing the next prompt. I also calculated WCAG contrast ratios instead of judging colors by eye.

## Where AI Helped Most
AI was fastest at turning a text concept into a complete, consistent first draft. From `ui_concept.md` alone, v1 had all three screens with matching colors, category icons, and a tab bar in one pass. It also applied precise revision instructions reliably. When v2 asked to "replace the donut with one progress bar per category showing spent / budget", it delivered exactly that. Concrete instructions with exact values (hex colors, 44 px keys) produced results I could verify with a calculation.

## Where It Struggled
The AI did exactly what was asked and nothing more. Accessibility was never in the first prompt, so v1 shipped with gray text at **3.07:1**, below the 4.5:1 minimum, and nothing in the output flagged it. It also introduced problems while fixing others. In v2, adding features to Add Expense made the keypad **cover the "Business expense" row**, and the AI didn't notice. In v3, "fix text contrast" fixed every piece of text but left the progress bars at **1.47:1**, because bars aren't text. A small style conflict also turned the red "Over" label gray. The AI couldn't see its own rendered output, so it couldn't catch any of this.

## How Iterations Improved the Design
Each iteration had one focus, which made progress measurable:
- **v1 → v2 (hierarchy)**: the dashboard went from *showing* spending to *answering* "am I on budget?". Food & dining is red, full, and named in an alert.
- **v2 → v3 (usability/accessibility)**: every text contrast passes AA, the overlap was fixed by grouping optional fields behind "More details ›", and over-budget status uses an icon and text, not color alone.

The final evaluation scored **3.9 / 5**. Honestly, v3 is much better but not finished.

## Lessons Learned
1. **Review the rendered output, not the code.** Every real bug (overlap, clipped rows, the gray label) was found by looking at the screenshot.
2. **Name the problem and the fix.** "Make it better" gives random changes; "replace X with Y because Z" gives the right ones.
3. **Put accessibility in the first prompt**, with numbers. AI won't add constraints you didn't give it.
4. **One focus per iteration** makes it clear which prompt caused which change, including new bugs.
5. **Measure instead of trusting.** "Looks readable" was wrong three times. The contrast formula took seconds and was never wrong.

AI made the drafts fast. The design got good because of the review loop between them.
