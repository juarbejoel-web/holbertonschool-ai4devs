# Microservices Architecture – ConciergeRide

The same app is split into **independent services**. Each one owns its own data, is deployed on its own, and scales on its own. Clients go through an API Gateway. Services talk through **synchronous REST** when an answer is needed immediately, and through **asynchronous events** on a message bus for everything else. Diagram: `microservices_architecture.mmd`.

## Services
- **API Gateway**: The single entry point for all clients. Handles routing, TLS, rate limiting and JWT token checks before requests reach any service.
- **Auth Service**: Login, JWT tokens and roles (concierge, guest, chauffeur, dispatcher, finance, admin). Owns the Auth DB.
- **Booking Service**: Creates, edits and cancels bookings and checks flight status for airport pickups. Calls Pricing for a quote and publishes `BookingCreated` / `BookingCancelled`.
- **Pricing Service**: Returns fixed quotes from route, vehicle class and wait-time rules. It doesn't depend on other services, so a slow dispatch never slows down quotes.
- **Dispatch Service**: Listens for `BookingCreated`, offers the trip to eligible drivers (checking availability with the Fleet service), handles the 3-minute accept window and fallback, and publishes `DriverAssigned` or `NoDriverFound`.
- **Tracking Service**: Takes in GPS pings from up to 1,000 drivers at once, stores live positions in Redis and history in a time-series DB, calculates ETAs, serves the guest tracking page, and publishes `TripStarted`, `DriverDelayed` and `TripCompleted`. This is the busiest service, so it scales on its own.
- **Payment Service**: Listens for `TripCompleted`, charges the guest card or adds the trip to the hotel invoice, and runs weekly chauffeur payouts. It is the only service in PCI scope, which keeps the compliance audit small.
- **Notification Service**: Subscribes to trip events and sends bilingual SMS, email and push messages. It has no database of its own; message templates are kept in config.
- **Rating Service**: Sends a rating request after `TripCompleted`, stores ratings, computes reliability scores and publishes `LowRatingReceived` so dispatchers get alerted.
- **Fleet and Admin Service**: Hotels, fleets, chauffeurs, vehicles and license verification. It is the source of truth for which drivers are allowed to drive.
- **Analytics Service**: Consumes every event into a data warehouse for revenue reports for each hotel, on-time dashboards and demand forecasting.
- **Event Bus (Kafka / RabbitMQ)**: Carries events between services, so a failing consumer, such as notifications, never blocks a booking.

## Key Interactions
1. Concierge books → **Booking** asks **Pricing** for a quote (REST) → saves the booking → publishes `BookingCreated`.
2. **Dispatch** consumes `BookingCreated` → assigns a chauffeur → publishes `DriverAssigned` → **Notification** texts the confirmation to the concierge and the guest.
3. Chauffeur drives → **Tracking** streams the location to the guest page → publishes `TripCompleted`.
4. `TripCompleted` → **Payment** charges or invoices, **Rating** sends the rating request, and **Analytics** records the trip.

## Monolith vs. Microservices – Trade-offs
| Concern | Monolith | Microservices |
|---------|----------|---------------|
| Team size needed | 2–4 devs | Usually 1 team per few services |
| Deploy | One app, all at once | Each service on its own |
| Scaling | Whole app | Only the busy service (Tracking) |
| Failure impact | One bug can stop everything | Failures stay inside one service; the event bus queues the rest |
| Data consistency | One DB transaction | Eventual consistency; needs retries and sagas (e.g. charge failed → mark the booking unpaid) |
| PCI scope | Whole app | Payment Service only |
| Operating cost | Low | Higher (gateway, bus, monitoring, many DBs) |

**Recommendation**: Launch as a well-modularized monolith, then split off **Tracking** first (highest load) and **Payment** second (smaller PCI scope) once traffic or compliance makes it worth it. Microservices solve scaling and team problems that ConciergeRide doesn't have yet.
