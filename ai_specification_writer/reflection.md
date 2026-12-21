# Reflection on AI-Assisted Specification Writing

## Introduction
I used AI prompts to write the specification for ConciergeRide, a platform where hotel concierges book vetted chauffeurs for guests. It covers a product idea, 12 user stories, a tech spec with 10 API endpoints, and an architecture diagram. I then cross-checked every document and recorded 13 refinements in `refined_spec.md`. I work in luxury transportation, so I could judge the spec against real work.

## AI Strengths
AI was best at **producing structure quickly**: consistent stories ("As a ... I want ... so that ..."), acceptance criteria with numbers, and data-model tables with types. It covered things beginners forget, such as refresh tokens, rate limits, a booking status lifecycle, and error codes like `410 OFFER_EXPIRED`. It also followed templates reliably. Every story had a priority and three criteria, and every endpoint had a method, path and parameters.

## AI Weaknesses
Each document was **consistent with itself but not with the others**. Story 4 gave chauffeurs 3 minutes to accept, while Story 3 required one within 5 minutes, so after one decline the next chauffeur had only 2. Story 5 said tracking updates every 30 seconds; the app concept promised under 5 seconds. The AI also wrote criteria that **sound testable but aren't**, like "submitted in under 60 seconds", which measures a person's typing speed. It also mixed "driver" and "chauffeur" for one role.

## Prompt Design: Easy vs Hard Prompt Types
**Easy prompt types** had a fixed format and clear inputs. "Generate 12 user stories with role, goal, benefit, 3 acceptance criteria and a priority" worked on the first try. So did "List the data models with field, type and constraints." The format did most of the work.

**Hard prompt types** needed judgment across documents. Each draft passed its own format, but review and prioritization depend on the other files. "Prioritize these stories" ranked bilingual messages lowest, even though the product idea called bilingual support a key differentiator, because the prompt only included the stories. Prompts that compare or prioritize need every related document pasted in.

## Key Prompt Elements: Role, Tone, Placeholders
- **Role**: The tech spec prompt used a senior backend engineer role. The output included error codes, a status lifecycle and idempotency-ready payments, not just paths like the task's `POST /login` example. The role set the depth.
- **Tone**: Neutral instructions produced confident drafts that never flagged their own conflicts. Next time, I'll test a skeptical reviewer tone ("assume every number is wrong until checked") against a neutral one on the same documents.
- **Placeholders**: These had the most visible effect. Filling the constraints with "card data is never stored; Puerto Rico tourism licensing applies" put payment tokenization and a `tourism_license_no` field directly into the spec. Where placeholders were vague, the output was generic.

## Human Role
Human review mattered in three places. **Cross-checking**: the conflicts only appeared side by side. **Domain knowledge**: flights land late, so on-time scoring had to use the adjusted pickup time, and a guest's tracking link must never show the chauffeur's phone number. The AI raised neither issue. **Risk judgment**: the payment endpoint had no idempotency key, so a retry could charge a guest twice.

## Surprising Successes and Failures
The best success: asked "how can the price never change?", the AI split `POST /quotes` from `POST /bookings`, which made the fixed price enforceable. The biggest failure was the priority contradiction above. The AI knew the feature mattered and still ranked it last.

## Lessons Learned and Future Improvements
- AI drafts the first 80% fast; the last 20% is the real spec.
- Review across documents. Keep every number (timeouts, rates) in one table.
- Rewrite each criterion as a pass/fail test.
- Ask about failure cases directly: retries, late flights, guests with no account.
- Next time, build a reusable "spec reviewer" prompt template with a QA role, a skeptical tone, and placeholders for all related documents.
