---
title: "Lesson 2: A Seat, a Hold, and a Deadline"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-08
topic: system-design
tags: [reservations, leases, lazy-expiry, domain-modelling, testing]
link: "https://javatsc.substack.com/p/lesson-2-a-seat-a-hold-and-a-deadline"
gmail_thread: "1a25353fc29400b0"
---

## Summary

Lesson 2 of a course building a ticketing system (TicketFlow) models seat reservations in a single in-memory Java process. A hold is a lease with a deadline and a booking is an immutable fact, kept as separate types. Instead of a background sweeper, every read and write settles expired holds lazily against an injected clock, which makes expiry correct without a job and testable without sleeping.

## Key takeaways

- Model reserve-then-pay as a lease (Hold: ACTIVE then exactly one of CONFIRMED, RELEASED, EXPIRED) plus a fact (Booking, immutable); a single status field with a timestamp leaks deadline logic into every query.
- Lazy expiry: before touching a seat, check "is its hold past the deadline as of now?" and release it on the spot; a stalled sweeper would leave seats held forever with no alarm.
- Inject a `Clock` so tests advance time in one call instead of sleeping for minutes; treat the deadline instant itself as expired.
- Give each entity one method per legal state transition and throw on anything else.
- Stamp a request ID in a filter and attach it to every emitted event to trace a request across components.
- Gotcha: when counting a buyer's active holds, settle expired holds first, or dead holds still read as ACTIVE. The read-then-write in `placeHold` is a deliberate race left for a later lesson.

## Links

- [ticketflow-java: ticketflow-lesson-2](https://github.com/sysdr/ticketflow-java/tree/main/ticketflow-lesson-2) — Companion code for the lesson: Venue, Seat, Hold and Booking types, an InventoryService that settles expired holds lazily against an injected Clock, a request-id filter, tests and a demo script. (not read: failed)

## Packages and tools

- [java.time.Clock](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html) — JDK clock abstraction injected into the inventory service so tests can advance time instead of sleeping. · area: utilities
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the TicketFlow course is built on; its domain and service code stays framework-free. · area: web-frameworks
- [OpenJDK](https://openjdk.org/) — The open-source Java platform; the labs need a JDK (Java 21+ for the Discord course, JDK 25 for TicketFlow), not just a JRE. · area: runtime
- [Apache Maven](https://maven.apache.org/) — Java build and dependency tool (3.9+) that the setup and build scripts call. · area: build-tooling
- [Docker](https://www.docker.com/) — The lesson ships a Dockerfile (`docker build -t ticketflow:lesson-2 .`) as an alternative to the build scripts. · area: devops-infra

## Worth learning next

- Implementing seat holds with Redis TTLs or Postgres row locks (`SELECT ... FOR UPDATE SKIP LOCKED`) in Node.js.
- Fake timers and clock injection for testing time-based logic in Node (e.g. Vitest or Jest fake timers).

## Source

- Issue on the web: https://javatsc.substack.com/p/lesson-2-a-seat-a-hold-and-a-deadline
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25353fc29400b0)
