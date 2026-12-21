# User Stories – ConciergeRide

12 user stories for the product in `product_idea.md`. They were generated with AI assistance and reviewed for clear acceptance criteria that can be tested.

Priority scale: **MVP** (required for launch) · **High** (soon after launch) · **Medium** · **Low**.

### User Story 1
As a hotel concierge, I want to book a chauffeur for a guest from one screen so that I can confirm transportation while the guest is still at my desk.

**Acceptance Criteria**:
- Concierge enters guest name, pickup, destination, date/time and vehicle class on a single form.
- The booking is submitted in under 60 seconds and gets a booking ID.
- The form blocks pickup times in the past or less than 30 minutes from now.

**Priority**: MVP

### User Story 2
As a hotel concierge, I want to see a fixed price before I confirm so that I can tell the guest the exact cost with no surprises.

**Acceptance Criteria**:
- The price appears as soon as pickup, destination and vehicle class are filled in.
- The confirmed price never changes unless the concierge edits the booking.
- The price breakdown (base fare, wait time, gratuity) is visible on demand.

**Priority**: MVP

### User Story 3
As a hotel concierge, I want an instant confirmation with the chauffeur's name, photo and vehicle so that I can reassure the guest about who is coming.

**Acceptance Criteria**:
- Within 5 minutes of booking, a driver is assigned and their name, photo, vehicle model and plate are shown.
- If no driver accepts within 5 minutes, the concierge and the dispatcher are both alerted.
- The confirmation can be shared with the guest by SMS or email in one tap.

**Priority**: MVP

### User Story 4
As a chauffeur, I want to receive full trip details as soon as I am assigned so that I can plan my route and arrive on time.

**Acceptance Criteria**:
- The chauffeur gets a push notification with pickup, destination, time, guest name and special notes.
- The chauffeur must accept or decline within 3 minutes, or the trip is offered to the next driver.
- Accepted trips appear in the chauffeur's schedule, sorted by pickup time.

**Priority**: MVP

### User Story 5
As a hotel guest, I want a live tracking link for my chauffeur so that I know exactly when to come down to the lobby.

**Acceptance Criteria**:
- The guest receives an SMS link that opens a map without needing to install an app or create an account.
- The map shows the car's location and an ETA that updates at least every 30 seconds.
- The link stops working 1 hour after the trip ends.

**Priority**: High

### User Story 6
As a fleet dispatcher, I want to assign or reassign drivers and vehicles from a dashboard so that every booking is covered even when plans change.

**Acceptance Criteria**:
- The dashboard lists all bookings for today and tomorrow with status (unassigned, assigned, en route, completed).
- The dispatcher can reassign a booking in 2 clicks, and both drivers and the concierge are notified.
- The dashboard won't double-book a driver or vehicle at overlapping times.

**Priority**: MVP

### User Story 7
As a hotel concierge, I want airport pickups to follow the guest's flight status so that the chauffeur is there when the guest lands, even if the flight is delayed.

**Acceptance Criteria**:
- The concierge can add a flight number to an airport pickup.
- If the flight is delayed by more than 15 minutes, the pickup time updates and the chauffeur is notified.
- The concierge can see the current flight status on the booking.

**Priority**: High

### User Story 8
As a chauffeur, I want to be paid automatically after each completed trip so that I don't have to chase invoices.

**Acceptance Criteria**:
- A trip marked completed creates a payout record with the trip amount and the chauffeur's share.
- Payouts are sent on a weekly schedule, and the chauffeur can see pending and paid amounts.
- Any adjustment (wait time, tolls) is shown as a separate line with a reason.

**Priority**: High

### User Story 9
As a hotel finance manager, I want a monthly invoice of all bookings charged to the hotel so that I can reconcile transportation costs quickly.

**Acceptance Criteria**:
- The invoice lists each trip with date, guest name, route, vehicle class and price.
- The invoice can be exported as PDF and CSV.
- Trips billed directly to guests are excluded from the hotel invoice.

**Priority**: Medium

### User Story 10
As a hotel guest, I want to rate my chauffeur after the trip so that the hotel knows which providers give great service.

**Acceptance Criteria**:
- The guest gets a rating link (1–5 stars + optional comment) after the trip ends.
- Each guest can submit only one rating per trip.
- Ratings below 3 stars alert the dispatcher within 1 hour.

**Priority**: Medium

### User Story 11
As a hotel concierge, I want to see each provider's on-time rate and average rating so that I can pick the most reliable option for important guests.

**Acceptance Criteria**:
- Each provider shows an on-time percentage and average rating for the last 90 days.
- A pickup counts as on time if the chauffeur checks in at or before the scheduled time.
- Providers with fewer than 10 trips are labeled "New" instead of showing a score.

**Priority**: Medium

### User Story 12
As a hotel guest, I want booking messages in my preferred language so that I understand my pickup details clearly.

**Acceptance Criteria**:
- The concierge can set the guest's language (English or Spanish) on the booking.
- All guest SMS and email messages are sent in that language.
- If no language is set, messages default to English.

**Priority**: Low
