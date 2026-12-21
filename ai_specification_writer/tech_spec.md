# Technical Specification – ConciergeRide

This spec turns `product_idea.md` and `user_stories.md` into a buildable design. It covers the system components, the core data models, and the REST API. The architecture diagram is in `system_architecture.mmd`.

**Terminology**: *chauffeur* = the person who drives (never "driver" in the API). *Booking* = a reservation requested by a concierge. *Trip* = the booking from the moment a chauffeur starts driving.

## System Components
| # | Component | Responsibility | Stories |
|---|-----------|----------------|---------|
| 1 | **API Gateway** | Single HTTPS entry point: routing, JWT validation, rate limiting (100 req/min per user) | all |
| 2 | **Auth Service** | Login, JWT issuing (15-min access token + 7-day refresh token), roles: `concierge`, `chauffeur`, `dispatcher`, `finance`, `admin` | all |
| 3 | **Booking & Pricing Service** | Create, edit and cancel bookings; fixed price quotes from route + vehicle class; flight tracking for airport pickups | 1, 2, 7 |
| 4 | **Dispatch Service** | Offers each booking to an eligible chauffeur with a 2-minute accept window; falls back to the next chauffeur; escalates to a dispatcher if none accepts within 5 minutes; prevents double-booking | 3, 4, 6 |
| 5 | **Tracking Service** | Takes in chauffeur GPS pings every 5 s, stores the live position in Redis, calculates the ETA, and serves the guest tracking page through a one-time token | 5 |
| 6 | **Payment Service** | Charges guest cards through the payment provider (tokenized; no card data stored), monthly hotel invoices, weekly chauffeur payouts | 8, 9 |
| 7 | **Notification Service** | Bilingual (EN/ES) SMS, email and push messages, triggered by booking and trip events | 3, 5, 10, 12 |
| 8 | **Rating Service** | One rating per trip through a one-time link; 90-day reliability score for each chauffeur | 10, 11 |

**External services**: payment provider (e.g. Stripe), SMS/email provider (e.g. Twilio, SendGrid), flight status API, maps/geocoding API.
**Storage**: PostgreSQL (system of record), Redis (live locations, sessions, dispatch timers), object storage (invoice PDFs).

## Data Models

### User
| Field | Type | Notes |
|-------|------|-------|
| `id` | UUID | Primary key |
| `role` | enum | `concierge` \| `chauffeur` \| `dispatcher` \| `finance` \| `admin` |
| `full_name` | string(120) | |
| `email` | string, unique | Login identifier |
| `phone` | string (E.164) | e.g. `+17875550123` |
| `password_hash` | string | bcrypt; never returned by the API |
| `hotel_id` | UUID, nullable | Required for `concierge` and `finance` |
| `fleet_id` | UUID, nullable | Required for `chauffeur` and `dispatcher` |
| `tourism_license_no` | string, nullable | Required for `chauffeur`; checked by an admin |
| `preferred_language` | enum `en` \| `es` | Default `en` |
| `is_active` | boolean | |
| `created_at` | timestamp (UTC) | |

### Booking
| Field | Type | Notes |
|-------|------|-------|
| `id` | UUID | Primary key; shown to users as `CR-XXXXXX` |
| `hotel_id` | UUID | FK → Hotel |
| `concierge_id` | UUID | FK → User (role `concierge`) |
| `chauffeur_id` | UUID, nullable | FK → User; set when a chauffeur accepts |
| `vehicle_id` | UUID, nullable | FK → Vehicle |
| `guest_name` | string(120) | Guests have no accounts |
| `guest_phone` | string (E.164) | Used for the SMS tracking link |
| `guest_language` | enum `en` \| `es` | Default `en` |
| `pickup_address`, `dropoff_address` | string | Geocoded to `*_lat` / `*_lng` |
| `pickup_at` | timestamp (UTC) | Must be ≥ 30 min in the future when created |
| `flight_number` | string, nullable | Turns on flight tracking |
| `vehicle_class` | enum | `sedan` \| `suv` \| `van` |
| `price_cents` | integer | Fixed at confirmation; integer cents avoid rounding errors |
| `billing` | enum | `hotel_account` \| `guest_card` |
| `status` | enum | `requested` → `assigned` → `en_route` → `arrived` → `in_progress` → `completed`; or `cancelled` / `unassigned` |
| `tracking_token` | string, unique | Random 32 bytes; expires 1 h after `completed` |
| `created_at`, `updated_at` | timestamp (UTC) | |

### Payment
| Field | Type | Notes |
|-------|------|-------|
| `id` | UUID | Primary key |
| `booking_id` | UUID, unique | FK → Booking (one payment per booking) |
| `amount_cents` | integer | Booking price + approved extras (wait time, tolls) |
| `method` | enum | `card` \| `hotel_invoice` |
| `provider_ref` | string, nullable | Payment-provider charge ID; **card numbers are never stored** |
| `invoice_id` | UUID, nullable | Set when billed to a monthly hotel invoice |
| `chauffeur_payout_cents` | integer | The chauffeur's share, paid weekly |
| `status` | enum | `pending` \| `captured` \| `failed` \| `refunded` |
| `created_at` | timestamp (UTC) | |

**Supporting models** (not detailed here): `Hotel`, `Fleet`, `Vehicle`, `TripLocation` (booking_id, lat, lng, recorded_at), `Rating` (booking_id unique, stars 1–5, comment), `Invoice`.

## API Endpoints
Base URL `https://api.conciergeride.example/v1`. JSON in and out. All endpoints except `/auth/login` and the token links (`/track/{token}`, `/ratings/{token}`) need `Authorization: Bearer <jwt>`. Errors use `{ "error": { "code": "...", "message": "..." } }`.

| # | Method | Path | Role | Purpose |
|---|--------|------|------|---------|
| 1 | POST | `/auth/login` | public | Get access + refresh tokens |
| 2 | POST | `/quotes` | concierge | Get a fixed price |
| 3 | POST | `/bookings` | concierge | Create a booking |
| 4 | GET | `/bookings/{id}` | concierge, dispatcher, chauffeur (own) | Booking details + status |
| 5 | POST | `/bookings/{id}/cancel` | concierge, dispatcher | Cancel a booking |
| 6 | POST | `/dispatch/offers/{offer_id}/respond` | chauffeur | Accept or decline an offer |
| 7 | POST | `/trips/{booking_id}/locations` | chauffeur | Send a GPS ping |
| 8 | GET | `/track/{token}` | public (token) | Guest tracking data |
| 9 | POST | `/payments/charge` | system / finance | Charge a completed booking |
| 10 | POST | `/ratings/{token}` | public (token) | Guest rates a trip |

### 1. POST /auth/login
- **Body**: `{ "email": string, "password": string }`
- **200**: `{ "access_token", "refresh_token", "expires_in": 900, "role" }`
- **Errors**: `401 INVALID_CREDENTIALS`; `429 TOO_MANY_ATTEMPTS` (5 failures → 15-min lockout)

### 2. POST /quotes
- **Body**: `{ "pickup_address", "dropoff_address", "pickup_at": ISO-8601, "vehicle_class" }`
- **200**: `{ "quote_id", "price_cents", "breakdown": { "base_cents", "distance_cents", "gratuity_cents" }, "valid_until" }` (valid for 15 min)
- **Errors**: `422 ADDRESS_NOT_FOUND`, `422 OUTSIDE_SERVICE_AREA`
- **SLA**: p95 < 1 s

### 3. POST /bookings
- **Body**: `{ "quote_id", "guest_name", "guest_phone", "guest_language"?, "flight_number"?, "billing", "notes"? }`
- **201**: Booking object (`status: "requested"`); dispatch starts automatically
- **Errors**: `409 QUOTE_EXPIRED`; `422 PICKUP_TOO_SOON` (< 30 min); `422 INVALID_PHONE`

### 4. GET /bookings/{id}
- **Path**: `id` (UUID)
- **200**: Booking + `chauffeur { name, photo_url, phone_masked }` + `vehicle { model, color, plate }` once assigned
- **Errors**: `404 NOT_FOUND` (also returned when the caller belongs to another hotel, so it doesn't reveal the booking exists)

### 5. POST /bookings/{id}/cancel
- **Body**: `{ "reason": string }`
- **200**: Booking (`status: "cancelled"`). The chauffeur and guest are notified. Cancelling less than 2 h before pickup charges a 50% fee.
- **Errors**: `409 ALREADY_STARTED` (status `in_progress` or later)

### 6. POST /dispatch/offers/{offer_id}/respond
- **Body**: `{ "action": "accept" | "decline" }`
- **200**: `{ "booking_id", "status" }`
- **Errors**: `410 OFFER_EXPIRED` (after 2 min); `409 SCHEDULE_CONFLICT`

### 7. POST /trips/{booking_id}/locations
- **Body**: `{ "lat": number, "lng": number, "recorded_at": ISO-8601, "speed_kmh"? }` (sent every 5 s while `en_route` / `in_progress`)
- **202**: accepted (no body)
- **Errors**: `403 NOT_ASSIGNED`; `409 TRIP_NOT_ACTIVE`

### 8. GET /track/{token}
- **Path**: `token` (from the guest's SMS)
- **200**: `{ "status", "chauffeur_first_name", "vehicle": { "model", "plate" }, "location": { "lat", "lng" }, "eta_minutes", "updated_at" }`
- **Errors**: `410 LINK_EXPIRED` (1 h after the trip is completed)

### 9. POST /payments/charge
- **Body**: `{ "booking_id", "extras": [{ "type": "wait_time" | "toll", "amount_cents", "reason" }]? }`
- **Headers**: `Idempotency-Key` (required, so a retry never double-charges)
- **201**: Payment object
- **Errors**: `402 PAYMENT_FAILED`; `409 ALREADY_CHARGED`

### 10. POST /ratings/{token}
- **Body**: `{ "stars": 1-5, "comment"?: string(500) }`
- **201**: `{ "rating_id" }`. If `stars < 3`, the dispatcher is alerted within 1 h
- **Errors**: `409 ALREADY_RATED`; `410 LINK_EXPIRED` (7 days)

## Non-Functional Requirements
- **Availability**: 99.9% for booking, dispatch and tracking
- **Performance**: quote p95 < 1 s; location update to the guest page < 5 s
- **Security**: TLS 1.2+, bcrypt passwords, hotel-scoped access for every query, audit log of booking changes
- **Compliance**: PCI DSS through the tokenizing payment provider; guest data deleted 24 months after the trip
