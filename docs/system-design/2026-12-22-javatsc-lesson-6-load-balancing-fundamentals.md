---
title: "Lesson 6 — Load Balancing Fundamentals"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-22
topic: system-design
tags: [load-balancing, nginx, spring-boot, docker-compose, latency]
link: "https://javatsc.substack.com/p/lesson-6-load-balancing-fundamentals-eaa"
gmail_thread: "1a29d625c5cc0b33"
---

## Summary

Lesson 6 of the TicketFlow course scales the single node that failed at 250 buyers/s by running two Spring Boot instances behind NGINX, with one upstream for round-robin and one for least-connections in the same run. A load generator mixes 80% fast bookings (about 30 ms) with 20% slow seat-map requests (400 ms) and a dashboard compares p50/p95/p99 per algorithm. The key lesson is when least-connections actually beats round-robin.

## Key takeaways

- Least-connections only beats round-robin when connection duration varies; for short, uniform requests the two give nearly identical distributions, so measure the slow-request p95 with mixed traffic before choosing.
- NGINX's open-source least_conn counts open TCP connections, not requests in flight; with HTTP/1.1 keep-alive one connection can carry many requests, so the counts mislead. Disable keep-alive in the load generator or use a response-time based method (least_time is NGINX Plus only).
- Expose two upstreams (/rr/ and /lc/) from one NGINX config to compare algorithms in a single load test.
- Tag every log line with an instance id (MDC) so you can see the distribution in logs without a metrics endpoint.
- When testing a mix change, keep total RPS constant and vary only the slow share, or you change two variables at once.
- Two instances behind a balancer break sticky in-memory sessions; statelessness is the next step.

## Links

- [ticketflow-lesson-06](https://github.com/sysdr/ticketflow-java-p/tree/main/ticketflow-lesson-06) — Lesson code: docker-compose with two app instances and NGINX, the two upstreams, the slow seat-map endpoint, the mixed load generator and the comparison dashboard. (not read: from issue text)

## Packages and tools

- [NGINX](https://nginx.org/) — Reverse proxy load-balancing the two instances with round-robin and least_conn upstreams. · area: http-networking
- [Spring Boot](https://spring.io/projects/spring-boot) — Framework for the TicketFlow service instances. · area: web-frameworks
- [Docker Compose](https://docs.docker.com/compose/) — Runs both app instances and NGINX locally. · area: devops-infra
- [Prometheus](https://prometheus.io/) — Scrapes active-connection counts from both instances. · area: observability

## Worth learning next

- Run two Node.js instances behind NGINX with mixed fast/slow endpoints and compare round-robin vs least_conn p95, with and without keep-alive.
- Make a Node.js service stateless (sessions in Redis or JWTs) so any instance can serve any request.

## Source

- Issue on the web: https://javatsc.substack.com/p/lesson-6-load-balancing-fundamentals-eaa
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29d625c5cc0b33)
