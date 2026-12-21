# Application Concept – ConciergeRide

## Application
ConciergeRide is a B2B booking platform where hotel concierges book vetted luxury chauffeurs for their guests in under 60 seconds. Every booking gets a fixed price, a named driver, and live tracking shared with the guest. It is launching first in Puerto Rico's hotel and tourism market.

## Core Features
- One-screen booking for concierges (guest, route, time, vehicle class)
- Fixed upfront pricing by route and vehicle class
- Automatic driver dispatch with accept/decline and fallback to the next driver
- Live GPS tracking shared with the guest by SMS link (no app needed)
- Flight tracking for airport pickups, with automatic pickup-time changes
- Payments: hotel invoicing, guest card payments, weekly chauffeur payouts
- Ratings and provider reliability scores (on-time rate, average rating)
- Bilingual notifications (English / Spanish) by SMS, email and push

## Users
- **Hotel Concierges**: book rides for guests and track them until the guest is dropped off
- **Hotel Guests**: receive confirmations, track the car, and rate the trip (no account needed)
- **Chauffeurs**: accept trips, navigate, update trip status, and get paid
- **Fleet Dispatchers**: assign and reassign drivers and vehicles, and watch every trip
- **Hotel Finance Managers**: review and export monthly invoices
- **Platform Admins**: onboard hotels and fleets, verify driver licenses, handle disputes

## Constraints
- **Scalability**: start with 50 hotels and 300 chauffeurs, and grow to 5,000 bookings/day and 1,000 GPS-streaming drivers at once without changing the architecture
- **Availability**: 99.9% uptime for booking and dispatch. A failed pickup means a guest stranded at the airport.
- **Latency**: price quote < 1 s; driver location updates delivered to the guest in < 5 s
- **Compliance**: PCI DSS (card payments go through a payment provider; card numbers are never stored), privacy rules for guest personal data (GDPR for EU guests, CCPA-style US practices), and Puerto Rico tourism transportation licensing for chauffeurs
- **Security**: role-based access (a concierge only sees their hotel's bookings), encryption in transit and at rest, audit log of booking changes
- **Platforms**: responsive web app for concierges, dispatchers and finance; native mobile app (iOS/Android) for chauffeurs; SMS/web links for guests
- **Localization**: English and Spanish across the whole product; USD only
- **Team / budget**: a small team (2–4 developers) at launch, so the system has to be simple to deploy and operate
