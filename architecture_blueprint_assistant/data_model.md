# Data Model – ConciergeRide

ER diagram: [data_model.mmd](./data_model.mmd). There are 10 entities: 4 core (User, Booking, Payment, Vehicle) and 6 supporting. The fields match the [ConciergeRide technical spec](../ai_specification_writer/tech_spec.md).

## Alignment with the Chosen Architecture
The [comparison](./architecture_comparison.md) chose a **modular monolith** at launch, so all tables live in **one PostgreSQL database**. Booking, dispatch, and payment can then commit in a single transaction. To keep a later split to microservices cheap, **each table has exactly one owner module**. Other modules read through that module's code, never with direct SQL joins across ownership lines.

| Owner module (future service) | Tables | Split-out note |
|-------------------------------|--------|----------------|
| Auth / Fleet & Admin | `HOTEL`, `FLEET`, `USER`, `VEHICLE` | Reference data; other services keep cached copies of the IDs |
| Booking & Pricing | `BOOKING` | System of record for every reservation |
| Dispatch | `DISPATCH_OFFER` | Offer timers also live in Redis |
| Tracking | `TRIP_LOCATION` | **First to split**: highest write volume, moves to a time-series DB |
| Payment | `PAYMENT`, `INVOICE` | **Second to split**: smaller PCI scope |
| Rating | `RATING` | Reads `BOOKING` only through events |

## Entities
- **Hotel**: id, name, billing_email, is_active. A partner hotel; owns its concierges, bookings, and invoices.
- **Fleet**: id, name, tourism_operator_license. A chauffeur company; owns its chauffeurs and vehicles.
- **User**: id, role, full_name, email (unique), phone, password_hash, hotel_id, fleet_id, tourism_license_no, preferred_language. One table for all staff roles. `hotel_id` is required for concierge/finance and `fleet_id` for chauffeur/dispatcher, enforced with a CHECK constraint on `role`. **Guests are not users**: they have no account and are stored on the booking.
- **Vehicle**: id, fleet_id, vehicle_class, model, plate (unique), seats. Matched to the booking's requested `vehicle_class`.
- **Booking**: id, hotel_id, concierge_id, chauffeur_id, vehicle_id, guest fields, addresses, pickup_at, flight_number, price_cents, billing, status, tracking_token (unique). The central entity. `chauffeur_id` and `vehicle_id` are null until an offer is accepted.
- **Dispatch Offer**: id, booking_id, chauffeur_id, offered_at, expires_at (offered_at + 2 min), response. One row per offer, so the history of who declined what is kept.
- **Trip Location**: id, booking_id, lat, lng, recorded_at. One GPS ping every 5 s during a trip; it uses `bigint` ids because it is by far the largest table.
- **Payment**: id, booking_id (unique), invoice_id, amount_cents, method, provider_ref, chauffeur_payout_cents, status, idempotency_key (unique). At most **one payment per booking**, enforced by the unique `booking_id`. The unique `idempotency_key` blocks double charges.
- **Invoice**: id, hotel_id, period_start, period_end, total_cents, status. A monthly bill grouping a hotel's `hotel_account` payments.
- **Rating**: id, booking_id (unique), stars (1–5), comment, created_at. At most **one rating per trip**, enforced by the database, not just the app.

## Relationships (cardinality)
| Relationship | Type | Rule |
|--------------|------|------|
| Hotel → User | 1 : many | A concierge belongs to one hotel |
| Fleet → User / Vehicle | 1 : many | A chauffeur and a vehicle belong to one fleet |
| User (concierge) → Booking | 1 : many | Each booking has exactly one creator |
| User (chauffeur) → Booking | 0..1 : many | Optional until assigned |
| Booking → Dispatch Offer | 1 : many | Retries create new offers |
| Booking → Trip Location | 1 : many | Only while `en_route` / `in_progress` |
| Booking → Payment | 1 : 0..1 | Created when the trip is completed |
| Invoice → Payment | 0..1 : many | Card payments have no invoice |
| Booking → Rating | 1 : 0..1 | Single-use token link |

## Design Decisions
- **Money in integer cents** (`price_cents`, `amount_cents`): avoids floating-point rounding errors (e.g. a $100 split three ways losing a cent).
- **UUID primary keys**: safe to expose in URLs and to generate in separate services after a split.
- **No card data**: `provider_ref` stores only the payment provider's charge ID, which keeps the database out of PCI card-storage scope.
- **Guest data on the booking**: keeps guests account-free and makes the 24-month deletion rule a simple update on old bookings.
- **Key indexes**: `BOOKING(hotel_id, pickup_at)` for the concierge list, `BOOKING(chauffeur_id, pickup_at)` for schedule conflicts, `TRIP_LOCATION(booking_id, recorded_at)` for tracking.
