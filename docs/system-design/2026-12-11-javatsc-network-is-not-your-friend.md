---
title: "Lesson 3: The Network Is Not Your Friend"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-11
topic: system-design
tags: [distributed-systems, fallacies, timeouts, fault-injection, retries]
link: "https://javatsc.substack.com/p/lesson-3-the-network-is-not-your"
---

## Summary
The TicketFlow course puts a network between client and server for the first time and introduces the eight fallacies of distributed computing. A fault-injecting proxy (delay, drop request, drop reply, trickle bytes) shows that a client facing silence can't tell "request lost" from "reply lost". The lab compares what the client believed with the server's ground truth, and traces each request id through proxy, edge and service. The central lesson: a timeout tells you about your own patience, not about the server.

## Key takeaways
- When the reply is lost, the work happened but the client never heard. When the request is lost, nothing happened. Both look identical from the client side.
- Retrying after a lost reply hit the client's own hold (HTTP 409). Retrying after a lost request succeeded. Retries need idempotency or ownership checks.
- Real incidents cited: a 2021 configuration change that cut off data centers and the internal tools needed to fix them, and a 43-second partition in 2018 that caused split writes and over 24 hours of degradation.
- A small TCP fault proxy reproduces lost requests, lost replies, slow links and thin pipes against any HTTP service in minutes.
- Propagate an X-Request-Id through every hop, so a grep shows exactly where a request died.
- A duplicate request was harmless here only because the seat was already held. Don't assume duplicates are always safe or always harmful.

## Worth learning next
- The eight fallacies of distributed computing
- Fault-injection tools such as Toxiproxy for local testing
- Latency budgets across a request's hops
