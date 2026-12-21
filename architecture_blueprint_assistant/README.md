# Architecture Blueprint – ConciergeRide

## Overview
**ConciergeRide** is a B2B booking platform where hotel concierges book vetted luxury chauffeurs for their guests in under a minute. Every booking gets a fixed price, a named chauffeur, and a live tracking link texted to the guest. It launches in Puerto Rico's hotel and tourism market. There are six user types: concierges, guests, chauffeurs, dispatchers, hotel finance managers, and admins. The hardest constraints are 99.9% availability for dispatch (a failed pickup means a guest stranded at the airport), PCI compliance for card payments, bilingual English/Spanish messages, and a small 2–4 person engineering team. Full details: [app_concept.md](./app_concept.md).

## Project Files
| Deliverable | Files |
|-------------|-------|
| Application concept | [app_concept.md](./app_concept.md) |
| Monolithic design | [monolith_architecture.mmd](./monolith_architecture.mmd), [monolith_description.md](./monolith_description.md) |
| Microservices design | [microservices_architecture.mmd](./microservices_architecture.mmd), [microservices_description.md](./microservices_description.md) |
| Comparison matrix | [architecture_comparison.md](./architecture_comparison.md) |
| Data model | [data_model.mmd](./data_model.mmd), [data_model.md](./data_model.md) |

## Key Architecture Choices
1. **Start with a modular monolith.** One deployable backend with 8 modules (auth, booking and pricing, dispatch, tracking, payments, notifications, ratings, admin), one PostgreSQL database, and Redis for live locations and dispatch timers.
2. **Design for a later split.** The microservices version already exists on paper: 11 services behind an API Gateway, talking through REST and events such as `BookingCreated` and `TripCompleted`. The monolith's module boundaries follow those services exactly.
3. **One owner per table.** Every table belongs to one module, so a module can become a service without untangling shared tables.
4. **Money safety first.** Prices are stored in integer cents, card data is never stored, and each payment has a unique idempotency key so a retry never charges twice.

## Monolith vs Microservices
The [comparison matrix](./architecture_comparison.md) scores 9 aspects: the **monolith wins 5** (deployment, development complexity, data consistency, operating cost, latency) and **microservices win 4** (scalability, fault tolerance, PCI scope, team scalability).

The main insight is that **neither architecture is "better". They are better at different times.** The monolith wins on what matters on day one: a small team, low cost, and the guarantee that a booking is never confirmed but unpaid, because it all happens in one database transaction. Microservices win on what matters at scale: the Tracking module takes about 200 GPS writes per second, far more than the rest of the system. So the plan names **measured triggers** for splitting instead of guessing. Tracking goes first when GPS load slows quotes past 1 second, then Payment when the PCI audit scope gets too expensive, then Notification when provider outages start to affect bookings.

## Data Model
The [ER diagram](./data_model.mmd) defines 10 entities: Hotel, Fleet, User, Vehicle, Booking, Dispatch Offer, Trip Location, Payment, Invoice, and Rating. **Booking** is the center: it links the hotel, the concierge who created it, the assigned chauffeur and vehicle, and its payment and rating. Database constraints enforce business rules directly: one payment per booking, one rating per trip, and unique plates and tracking tokens. Guests are stored on the booking instead of as users, which keeps them account-free and makes data deletion simple. See [data_model.md](./data_model.md) for cardinalities, owner modules, and indexes.

## Lessons Learned on AI's Contribution
AI was most useful for **breadth and speed**. It drafted the concept, both architectures, the Mermaid diagrams, and the data model in a fraction of the time, and it rarely forgot a standard part (gateway, event bus, indexes, idempotency). It was also good at listing trade-offs in a balanced way.

Human judgment was needed in three places:
- **Choosing.** The AI could argue for both architectures equally well. Deciding *which one, when, and what triggers the change* required knowing the team size, budget, and the cost of a stranded guest.
- **Checking consistency.** Numbers and terms drifted between documents (for example, "driver" vs "chauffeur" and different tracking intervals). Those were caught by comparing files side by side, not by the AI.
- **Verifying output.** Mermaid diagrams from AI can look right and still fail to render, so each `.mmd` file should be checked in a renderer before it is trusted.

The overall lesson: AI is an excellent architecture *drafting* partner, but the blueprint becomes trustworthy only after a human picks the trade-offs and checks every claim against the real constraints.
