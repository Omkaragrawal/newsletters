---
title: "Lesson 4: The Request Lifecycle and Latency Budgets"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-15
topic: backend-apis
tags: [latency, observability, timeouts, spring-boot]
link: "https://javatsc.substack.com/p/lesson-4-the-request-lifecycle-and"
gmail_thread: "1a27760625adf343"
---

## Summary

The TicketFlow course follows one seat booking hop by hop and gives each hop a slice of a 300 ms latency budget: 150 ms payment, 60 ms wire and queue, 10 ms venue lock, 15 ms work, 5 ms reply, 60 ms reserve. Each hop reports its duration in the `Server-Timing` response header, and the client computes the unowned wire time by subtracting. A lab then slows the link or the payment and blames each booking on the hop furthest over its slice.

## Key takeaways

- Give every request a latency budget split into per-hop slices plus an unassigned reserve; a test should check that slices plus reserve equal the total, and taking new work out of the reserve until it is zero makes every small stumble a miss.
- The wire (connection, network, waiting for a thread) has no owner on the server; measure it as client total minus the server's reported hops and give it its own slice.
- Ship durations, not timestamps, so machines never need to agree on the clock; the standard `Server-Timing` header carries each hop's duration back to the client.
- Count nested calls once: only the outermost lock call reports time, so a hold inside a booking isn't double-counted.
- Propagate the remaining time as a deadline (like gRPC deadlines) so downstream services can give up instead of working on answers nobody waits for.

## Links

- [ticketflow-java, lesson 4 (GitHub)](https://github.com/sysdr/ticketflow-java/tree/main/ticketflow-lesson-4) — The lesson's code: the booking endpoint, per-request stopwatch, Server-Timing header and the latency-budget lab. (not read: from issue text)

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Java framework the TicketFlow service is built on · area: web-frameworks
- [gRPC](https://grpc.io/) — RPC framework whose call deadlines carry the remaining time with the request · area: http-networking

## Worth learning next

- Adding a Server-Timing header from Express or Fastify middleware
- Deadline propagation across Node.js services (AbortSignal.timeout)
- OpenTelemetry spans as the production version of per-hop timing

## Source

- Issue on the web: https://javatsc.substack.com/p/lesson-4-the-request-lifecycle-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27760625adf343)
