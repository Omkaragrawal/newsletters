---
title: "Lesson 1: Why One Server Isn't Enough"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-04
topic: system-design
tags: [capacity-planning, queueing, thread-pools, load-shedding]
link: "https://javatsc.substack.com/p/lesson-1-why-one-server-isnt-enough"
gmail_thread: "1a23eba7242805f4"
---

## Summary

The first hands-on lesson of the TicketFlow series simulates a ticket-sale stampede against a single Java server with a 50-thread pool and a 25 ms booking. It shows how a crowd turns into an invisible queue, why abandoned requests still consume capacity, and how to compute an endpoint's ceiling from thread count and per-request time.

## Key takeaways

- Concurrency demand is arrival rate times service time: 10,000 arrivals per second at 25 ms each means about 250 bookings in flight, against a capacity of 50 threads; the difference becomes a queue.
- Ceiling = threads / per-request time: 50 threads and 25 ms give roughly 2,000 requests per second.
- The server cannot see the queue: counters that move only when a thread picks up a request report thousands of waiting users as nothing.
- Abandoned requests are not cancelled: a client that gives up still leaves work in the queue, so the server finishes bookings nobody is waiting for. Propagating a deadline header lets the server detect late work.
- Serve monitoring dashboards from a separate port and thread pool so they do not freeze with the overloaded app.
- Doing expensive work before claiming the scarce resource (seat) wastes capacity; Ticketmaster's 2022 Eras Tour presale is the real-world reference for this kind of overload.

## Links

- [ticketflow-java: ticketflow-lesson-1](https://github.com/sysdr/ticketflow-java/tree/main/ticketflow-lesson-1) — Companion code for the lesson: a single server with a 50-thread pool and 25 ms work-first booking, an atomic seat counter, a virtual-thread stampede client with a deadline header, and a dashboard on its own port. (not read: failed)

## Packages and tools

- [Apache Tomcat](https://tomcat.apache.org/) — The servlet container whose single thread pool TicketFlow starts with; its 50 threads set the endpoint's ceiling. · area: web-frameworks
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the TicketFlow course is built on; its domain and service code stays framework-free. · area: web-frameworks
- [OpenJDK](https://openjdk.org/) — The open-source Java platform; the labs need a JDK (Java 21+ for the Discord course, JDK 25 for TicketFlow), not just a JRE. · area: runtime
- [Apache Maven](https://maven.apache.org/) — Java build and dependency tool (3.9+) that the setup and build scripts call. · area: build-tooling
- [Docker Compose](https://docs.docker.com/compose/) — Runs the lesson's services with one `docker compose up --build`, as an alternative to the build scripts. · area: devops-infra

## Worth learning next

- Little's law and queueing basics applied to Node.js services (event loop plus connection and worker pools).
- Deadline propagation and load shedding: dropping requests whose client deadline has passed before doing the work.

## Source

- Issue on the web: https://javatsc.substack.com/p/lesson-1-why-one-server-isnt-enough
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23eba7242805f4)
