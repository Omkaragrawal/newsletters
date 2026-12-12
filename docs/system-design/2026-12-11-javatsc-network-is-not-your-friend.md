---
title: "Lesson 3: The Network Is Not Your Friend"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-11
topic: system-design
tags: [distributed-systems, fallacies, timeouts, fault-injection, retries]
link: "https://javatsc.substack.com/p/lesson-3-the-network-is-not-your"
gmail_thread: "1a262d09ee4c773c"
---

## Summary
The TicketFlow course puts a network between client and server for the first time and introduces the eight fallacies of distributed computing. A fault-injecting proxy (delay, drop request, drop reply, trickle bytes) shows that a client facing silence can't tell "request lost" from "reply lost". The lab compares what the client believed with the server's ground truth, and traces each request id through proxy, edge and service. The central lesson: a timeout tells you about your own patience, not about the server.

## Key takeaways
- When the reply is lost, the work happened but the client never heard. When the request is lost, nothing happened. Both look identical from the client side.
- Retrying after a lost reply hit the client's own hold (HTTP 409). Retrying after a lost request succeeded. Retries need idempotency or ownership checks.
- Real incidents cited: Facebook's October 2021 outage, a configuration change that cut off data centers and the internal tools needed to fix them, and GitHub's 43-second partition in October 2018, which caused split writes and over 24 hours of degradation.
- A small TCP fault proxy reproduces lost requests, lost replies, slow links and thin pipes against any HTTP service in minutes.
- Propagate an X-Request-Id through every hop, so a grep shows exactly where a request died.
- A duplicate request was harmless here only because the seat was already held. Don't assume duplicates are always safe or always harmful.

## Links

- [ticketflow-java: ticketflow-lesson-3](https://github.com/sysdr/ticketflow-java/tree/main/ticketflow-lesson-3) — Companion code for the lesson: a FaultProxy on port 8082 that can delay, drop the request, drop the reply or trickle bytes, a raw-socket lab client with its own patience clock, and a fallacy-lab page comparing client belief with server truth. (not read: failed)

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the TicketFlow course is built on; its domain and service code stays framework-free. · area: web-frameworks
- [OpenJDK](https://openjdk.org/) — The open-source Java platform; the labs need a JDK (Java 21+ for the Discord course, JDK 25 for TicketFlow), not just a JRE. · area: runtime
- [Apache Maven](https://maven.apache.org/) — Java build and dependency tool (3.9+) that the setup and build scripts call. · area: build-tooling
- [Docker Compose](https://docs.docker.com/compose/) — Runs the lesson's services with one `docker compose up --build`, as an alternative to the build scripts. · area: devops-infra

## Worth learning next
- The eight fallacies of distributed computing
- Fault-injection tools such as Toxiproxy for local testing
- Latency budgets across a request's hops

## Source

- Issue on the web: https://javatsc.substack.com/p/lesson-3-the-network-is-not-your
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a262d09ee4c773c)
