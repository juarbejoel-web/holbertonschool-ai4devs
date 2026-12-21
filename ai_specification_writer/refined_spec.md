# Refined Specification – ConciergeRide

A review of the AI-assisted first drafts (`product_idea.md`, `user_stories.md` and `architecture_blueprint_assistant/app_concept.md`) **against each other**. Each item shows the **Original** text, the **Refined** text, and **Why**. The refined decisions are the ones used in `tech_spec.md`. The original files are kept unchanged so this comparison stays true.

## 1. Consistency Across Documents
- **Original** (User Story 3): "Within 5 minutes of booking, a driver is assigned..." **+** (User Story 4): "The chauffeur must accept or decline within 3 minutes, or the trip is offered to the next driver."
- **Refined**: Each chauffeur has a **2-minute** accept window. If nobody has accepted after **5 minutes** in total, the booking moves to `unassigned` and the dispatcher is alerted.
- **Why**: With a 3-minute window, one decline uses 3 of the 5 minutes, leaving the second chauffeur only 2. The two stories contradicted each other, and neither was wrong alone.

- **Original** (User Story 5): "ETA that updates at least every 30 seconds." **vs** (app_concept.md): "driver location updates delivered to the guest in < 5 s."
- **Refined**: The chauffeur app sends GPS **every 5 s**; the guest page shows a location **no more than 10 s old**; the ETA is recalculated **every 30 s**.
- **Why**: Two documents gave different numbers for "tracking speed" because they measured different things. The refined version names all three separately (ping rate, display delay, ETA refresh).

- **Original**: "driver" and "chauffeur" used interchangeably (e.g. Story 3: "a driver is assigned and their name, photo..."; Story 4: "As a chauffeur...").
- **Refined**: **Chauffeur** everywhere (API fields `chauffeur_id`, events `ChauffeurAssigned`); a *Terminology* section was added to the tech spec.
- **Why**: Two words for one thing make developers wonder whether there are two roles, and they would end up with both `driver_id` and `chauffeur_id` in the code.

- **Original** (product_idea.md, Differentiators): bilingual support is part of being "Local-first". **vs** (User Story 12): bilingual messages are **Priority: Low**.
- **Refined**: User Story 12 → **Priority: MVP**, limited to English/Spanish guest SMS. A full Spanish interface for staff stays **Low**.
- **Why**: A feature can't be a key differentiator and also the last thing built. Splitting the story keeps the important part in the MVP and leaves the costly part for later.

## 2. User Stories

- **Original** (Story 1): "The booking is submitted in under 60 seconds and gets a booking ID."
- **Refined**: "The booking form has at most 7 required fields, and the API confirms the booking (`201`) in under 2 seconds at p95. A usability test target: a concierge completes a booking in under 60 seconds."
- **Why**: "Under 60 seconds" measured a person's typing speed, so no developer could make it pass or fail. The refined version separates what the system controls (fields, response time) from what usability testing measures.

- **Original** (Story 2): "The confirmed price never changes unless the concierge edits the booking."
- **Refined**: "The quoted price is valid for 15 minutes. After confirmation the price is fixed, except for extras shown as separate line items (wait time beyond 15 min, tolls), each with a reason."
- **Why**: The original conflicted with Story 8, which allows adjustments. Without a quote expiry, a price quoted last month could be booked today.

- **Original** (Story 10): "Each guest can submit only one rating per trip."
- **Refined**: "Each trip has a single-use rating link (valid 7 days). A second submission returns `409 ALREADY_RATED`."
- **Why**: Guests have no accounts, so "per guest" can't be enforced. "Per trip, by token" can.

- **Original** (Story 11): "A pickup counts as on time if the chauffeur checks in at or before the scheduled time."
- **Refined**: "...at or before the **current** pickup time, i.e. after any automatic flight-delay change (Story 7). Check-in = status `arrived`, recorded by the app within 50 m of the pickup address."
- **Why**: With flight tracking, the "scheduled time" changes, so the original could punish chauffeurs for late flights. "Checks in" also had no definition.

- **Original** (Story 5): "The link stops working 1 hour after the trip ends."
- **Refined**: Unchanged, plus: "The link is a random 32-byte token and reveals only the chauffeur's first name and vehicle, never the phone number."
- **Why**: The original was clear but said nothing about privacy. A public link that shows a chauffeur's phone number is a safety risk.

## 3. APIs

- **Original** (first draft endpoint list): `POST /login`
- **Refined**: `POST /auth/login { email, password }` → `{ access_token, refresh_token, expires_in, role }`; `401 INVALID_CREDENTIALS`, `429` after 5 failures.
- **Why**: The original listed only a method and path. A front-end developer needs the body, the response, and the error codes.

- **Original**: `POST /bookings/book`
- **Refined**: `POST /quotes` (get price) → `POST /bookings { quote_id, guest_name, guest_phone, billing, ... }`
- **Why**: "book" repeated the resource name, and the price had no source. Splitting quote and booking makes the fixed price (Story 2) enforceable, because a booking must use an unexpired `quote_id`.

- **Original**: `POST /driver/accept`
- **Refined**: `POST /dispatch/offers/{offer_id}/respond { action: "accept" | "decline" }`; `410 OFFER_EXPIRED`.
- **Why**: Covers decline as well as accept (Story 4), names the offer instead of implying it, uses the agreed term, and shows what happens after the 2-minute window.

- **Original**: `POST /payment/charge { booking_id }`
- **Refined**: `POST /payments/charge` with a required `Idempotency-Key` header and an `extras[]` array.
- **Why**: Without an idempotency key, a network retry can **charge the guest twice**. That's the most expensive bug in the whole spec, and the AI draft didn't mention it.

## Summary of Changes
| Area | Items refined | Main type of problem |
|------|---------------|----------------------|
| Cross-document consistency | 4 | Conflicting numbers, terms and priorities |
| User stories | 5 | Untestable or unenforceable criteria |
| APIs | 4 | Missing parameters, errors and safety (idempotency) |
