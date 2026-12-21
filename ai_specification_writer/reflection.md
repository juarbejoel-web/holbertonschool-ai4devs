# Reflection on AI-Assisted Specification Writing

## Introduction
I used AI to help write the full specification for ConciergeRide, a platform where hotel concierges book vetted chauffeurs for their guests. The output was a product idea, 12 user stories, a technical spec with data models and 10 API endpoints, and an architecture diagram. I then reviewed every document against the others and recorded 13 refinements in `refined_spec.md`. I chose this domain because I work in private luxury transportation, so I could judge whether the spec matched how the job really works.

## AI Strengths
AI was best at **producing structure quickly**. In minutes it gave consistent story formats ("As a ... I want ... so that ..."), acceptance criteria with real numbers, and data-model tables with types and constraints. It covered parts of a system that beginners usually forget: refresh tokens, rate limits, a full booking status lifecycle, and error codes like `410 OFFER_EXPIRED`.

It was also good at **following the template**. Every story got a priority and three criteria. Every endpoint got a method, a path and parameters. For a first draft, that consistency saves hours, and it also makes gaps easier to see in the review.

## AI Weaknesses
The AI's main weakness was that **each document was consistent with itself but not with the others**. The two clearest examples:
- User Story 4 gave chauffeurs 3 minutes to accept, while Story 3 required a chauffeur within 5 minutes. After one decline, the second chauffeur had only 2 minutes. Each story was reasonable alone; together they conflicted.
- User Story 5 said tracking updates every 30 seconds, while the app concept promised updates in under 5 seconds. Both numbers sounded precise, so neither looked wrong until I compared them.

The AI also wrote **criteria that sound testable but aren't**. "The booking is submitted in under 60 seconds" measures how fast a person types, not anything a developer can build or test. And it **mixed terms**, using "driver" and "chauffeur" for the same role, which would have led to two different field names in the code.

## Human Role
Human review mattered most in three places:
1. **Cross-checking documents.** The conflicts only showed up when I read the stories, the concept and the API side by side. The AI wrote each document without checking it against the others.
2. **Domain knowledge.** From real chauffeur work I know that flights land late. So "on time compared to the scheduled time" would unfairly punish chauffeurs whenever a flight was delayed, and the definition had to use the adjusted pickup time. I also know a guest tracking link must never show the chauffeur's personal phone number. The AI didn't raise either issue.
3. **Risk judgment.** The draft payment endpoint had no idempotency key, so a network retry could charge a guest twice. That one line is worth more than all the formatting, and it took a human asking "what's the worst thing that can happen here?"

## Surprising Successes and Failures
The biggest **success** surprised me: once I asked for it, the AI separated *quote* from *booking* (`POST /quotes`, then `POST /bookings` with a `quote_id`). That one change is what makes "the price never changes" enforceable instead of just a promise.

The surprising **failure** was priority. The product idea listed bilingual support as a key differentiator, but the stories made bilingual messages the lowest priority. The AI clearly knew the feature mattered, yet it ranked the feature as though it didn't.

## Lessons Learned
- **AI writes the first 80% fast; the last 20% is the actual spec.** Plan review time from the start.
- **Review across documents, not within them.** Put every number (timeouts, rates, limits) in one table and check for conflicts.
- **Rewrite every criterion as a pass/fail test.** If a developer can't write a test for it, it isn't finished.
- **Ask the AI for failure cases directly**: "What happens on retry? On a late flight? With no account?" It answers well when asked, but rarely brings these up unasked.
- **Domain expertise can't be replaced.** The most important refinements came from knowing how the job actually works, not from better prompting.
