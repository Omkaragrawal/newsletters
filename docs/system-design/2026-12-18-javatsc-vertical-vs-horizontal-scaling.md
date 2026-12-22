---
title: "Lesson 5: Vertical vs. Horizontal Scaling"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-18
topic: system-design
tags: [scalability, load-testing, capacity-planning, queueing, java]
link: "https://javatsc.substack.com/p/lesson-5-vertical-vs-horizontal-scaling"
gmail_thread: "1a286d38162ebbfb"
---

## Summary

Lesson 5 of the TicketFlow course benchmarks the in-memory booking service three ways (one small box, one big box, two small boxes) with an open-loop load generator, finding the arrival rate where p99 leaves the 200 ms budget. Scaling up needs no code change; scaling out doubles the knee but sells about 500 seats twice, because state still lives in each process. It also explains why most home-made load tests are closed-loop and hide the real limit.

## Key takeaways

- Use an open-loop load test: schedule each request's due time up front (`start + seq × interval`) and measure latency from that due time, not from when it was sent. A closed-loop test slows down with the server, so throughput looks flat and nothing times out even when real users would be queuing.
- Queues form before the CPU is full: a box whose maths says 125 requests a second hit its p99 knee near 100, with queue time in the hundreds of ms while the actual work (signing) still took about 8 ms.
- What decides up versus out is where the state lives: scaling up demands nothing of the code, scaling out demands that shared state (the seat map) has one home reachable over the network.
- Stack Overflow is the classic scale-up case: a very large site on a few powerful machines and one primary SQL Server.
- Warm the JVM and discard the warm-up numbers before measuring; define a healthy step as p99 within budget and report the highest healthy rate as the capacity number.

## Links

- [ticketflow-java, lesson 5 (GitHub)](https://github.com/sysdr/ticketflow-java/tree/main/ticketflow-lesson-5) — The lesson's code: CPU pool, open-loop load generator, benchmark service and the split-state audit. (not read: from issue text)

## Packages and tools

- [Apache Maven](https://maven.apache.org/) — Java build tool used to build and test the lesson. · area: build-tooling
- [Docker Compose](https://docs.docker.com/compose/) — Runs the small, big and paired boxes for the benchmark. · area: devops-infra

## Worth learning next

- Run an open-loop test against a Node.js service (k6's constant-arrival-rate executor or autocannon in fixed-rate mode) and find its p99 knee.
- Coordinated omission and why closed-loop benchmarks under-report latency; then move shared state to Redis or Postgres with row locks before scaling out.

## Source

- Issue on the web: https://javatsc.substack.com/p/lesson-5-vertical-vs-horizontal-scaling
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a286d38162ebbfb)
