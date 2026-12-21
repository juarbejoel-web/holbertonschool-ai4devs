# Architecture Comparison – Monolith vs Microservices (ConciergeRide)

Compares the two designs in [monolith_description.md](./monolith_description.md) and [microservices_description.md](./microservices_description.md), judged against ConciergeRide's real constraints from [app_concept.md](./app_concept.md): a 2–4 developer team, 50 hotels at launch growing to 5,000 bookings/day, 99.9% availability, and PCI compliance.

| Aspect | Monolith | Microservices | Winner & Why |
|--------|----------|---------------|--------------|
| **Scalability** | Scale the whole app by adding identical copies, even when only GPS tracking is busy | Scale each service on its own; Tracking can get 10 copies while Pricing runs 2 | **Microservices**: Tracking handles ~200 writes/s (1,000 chauffeurs × 1 ping every 5 s), far more than the rest of the system, and only it needs more capacity |
| **Deployment** | One build, one deploy, one rollback | Each service deploys separately; needs a CI/CD pipeline per service and versioned APIs | **Monolith**: one pipeline is something a 2–4 person team can run reliably; 8 pipelines are not |
| **Development Complexity** | Modules call each other directly; one codebase to understand and debug | Network calls, event contracts, retries, and distributed tracing to follow one booking | **Monolith**: debugging a booking means reading one stack trace, not following events through 5 services |
| **Data Consistency** | Booking, dispatch, and payment update in **one database transaction** | Each service owns its data; needs eventual consistency and sagas (e.g. charge failed → mark the booking unpaid) | **Monolith**: a booking can never be confirmed but unpaid, which matters more than anything else for a paid service |
| **Fault Tolerance** | A memory leak or crash in any module can stop booking and dispatch together | A failing Notification or Rating service doesn't stop bookings; the event bus queues messages until it recovers | **Microservices**: problems stay inside one service, which protects the 99.9% target for dispatch |
| **Operating Cost** | 1 app + 1 database + Redis: roughly 3–5 servers | Gateway, event bus, 8+ services, multiple databases, plus monitoring: roughly 3× the servers | **Monolith**: much cheaper while revenue comes from only 50 hotels |
| **Security & Compliance** | The whole app is in PCI scope, because payment code shares the process | Only the Payment Service is in PCI scope | **Microservices**: a smaller audit scope means a cheaper, faster PCI review |
| **Team Scalability** | Merge conflicts and tangled modules as the team grows past ~8 developers | Teams own services and ship without waiting for each other | **Microservices**, but only once there are several teams; with 2–4 devs the advantage is theoretical |
| **Performance (latency)** | In-process calls (microseconds); a quote needs no network hop | Every service-to-service call adds network latency (~1–10 ms each) | **Monolith**: easier to keep quotes under the 1 s target |

## Score
| Monolith | Microservices |
|----------|---------------|
| 5 (Deployment, Complexity, Consistency, Cost, Latency) | 4 (Scalability, Fault Tolerance, Compliance, Team Scalability) |

## Verdict
The score is close, so the deciding factor is **timing**. The monolith wins on things that matter on day one: team size, cost, and payment correctness. Microservices win on things that matter at scale. **Decision: launch as a modular monolith** with clear module boundaries and one owner module per table (see [data_model.md](./data_model.md)). Then split off services when a measured trigger is reached:
1. **Tracking first**: when GPS writes slow down other requests (p95 quote time > 1 s).
2. **Payment second**: when the PCI audit cost of the whole monolith is more than the cost of running a separate service.
3. **Notification third**: when SMS/email provider outages start affecting booking response times.
