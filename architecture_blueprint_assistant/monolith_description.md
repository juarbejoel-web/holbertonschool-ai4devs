# Monolithic Architecture – ConciergeRide

The whole backend is **one application** (one codebase, one deployment, one database). Modules call each other with ordinary function calls inside the same process. Diagram: `monolith_architecture.mmd`.

## Components
- **Client Apps**: Responsive web app for concierges, dispatchers and finance; a native mobile app for chauffeurs; a lightweight tracking page that guests open from an SMS link.
- **Load Balancer**: Sends HTTPS traffic to identical copies of the monolith. To scale, run more copies of the whole app.
- **Authentication and Roles Module**: Login, sessions and role-based access, so a concierge only sees their own hotel's bookings and a chauffeur only sees trips assigned to them.
- **Booking and Pricing Module**: Creates, edits and cancels bookings. Calculates the fixed price from route, vehicle class and wait-time rules. Checks flight status for airport pickups.
- **Dispatch Module**: Offers each booking to an eligible chauffeur, waits up to 3 minutes for an accept, falls back to the next driver, and prevents double-booking a driver or vehicle.
- **Trip Tracking Module**: Receives GPS pings from chauffeurs, keeps the latest positions in Redis, calculates ETAs and serves the guest tracking page.
- **Payments and Invoicing Module**: Charges guest cards through a payment provider, builds monthly hotel invoices (PDF/CSV) and calculates weekly chauffeur payouts. Card numbers never touch our servers.
- **Notification Module**: Sends bilingual SMS, email and push messages (confirmations, driver assigned, delays, rating requests).
- **Ratings and Reliability Module**: Stores guest ratings and computes each provider's on-time rate and 90-day average score.
- **Admin and Reporting Module**: Onboards hotels and fleets, verifies chauffeur licenses, handles disputes and reports revenue for each hotel.
- **PostgreSQL Database**: One shared relational database for all modules (users, hotels, bookings, trips, payments, ratings).
- **Redis Cache**: Fast in-memory store for live driver locations and sessions.
- **External APIs**: Payment provider, SMS/email provider, flight status, and maps/geocoding.

## Why a monolith fits ConciergeRide at launch
- **Small team**: 2–4 developers can build, test and deploy one app far faster than eight services.
- **Simple transactions**: booking, dispatch and payment can all update in one database transaction, so a booking can never end up confirmed but unpaid.
- **Low operating cost**: one deployment, one database and one set of logs to watch.

## Limitations
- One bug or memory leak in any module can take the whole app down, including dispatch.
- GPS tracking (high write volume) and invoicing (heavy batch jobs) can't be scaled separately. The whole app gets scaled.
- Every change, even a text fix in notifications, means redeploying everything.
- As the codebase grows, modules get more tangled and harder to change safely.
