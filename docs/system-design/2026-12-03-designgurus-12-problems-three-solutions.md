---
title: "12 System Design Problems with Three Possible Solutions Each"
source: "System Design Nuggets (Design Gurus)"
date: 2026-12-03
topic: system-design
tags: [trade-offs, rate-limiting, id-generation, news-feed, system-design-interview]
link: "https://designgurus.substack.com/p/12-system-design-problems-with-three"
gmail_thread: "1a23a136a8e8799c"
---

## Summary

Argues that a strong system design answer is a comparison of alternatives, not a single memorised architecture, and gives a framework for comparing them (correctness, latency, scalability, failure behaviour, operational complexity, cost, fit to requirements). The email version details three solutions each for URL-shortener ID generation, API rate limiting and news feed generation before truncating; the full post covers 12 problems.

## Key takeaways

- Comparison dimensions: guarantees and anomalies, common and worst-case latency, what hits a ceiling, failure behaviour, moving parts, cost, and whether it meets (not exceeds) requirements.
- ID generation: counter + base62 (shortest codes, coordination point; mitigate with block allocation and scrambling), hash + collision retry (dedup, needs unique constraint and retries), Snowflake-style IDs (no coordination, time-ordered, ~11 chars, clock-dependent).
- Rate limiting: fixed window (simple, allows 2N bursts at boundaries), sliding window log/weighted counter (accurate; weighted counter is the usual compromise), token bucket (allows bursts with a long-run rate; common default for public APIs).
- Distributed rate limiters need shared atomic state (e.g. Redis with Lua scripts) and an explicit fail-open vs fail-closed policy.
- News feed fan-out on read: cheap writes, always fresh, but expensive merges for users following many accounts; best for small graphs or early stage (fan-out on write and hybrids are the alternatives).
- When asked "why a queue?", name what it buys (decoupling, burst absorption) and what alternatives offer (synchronous simplicity, outbox consistency) before choosing.

## Links

- [12 System Design Problems with Three Possible Solutions Each](https://designgurus.substack.com/p/12-system-design-problems-with-three) — The article itself, which has no outbound links. The free part gives the comparison framework and three options each for URL-shortener ID generation and rate limiting, plus fan-out on read for news feeds; the remaining options and problems 4 to 12 are for paid subscribers.

## Worth learning next

- Token bucket rate limiter in Node.js with Redis and an atomic Lua script.
- Fan-out on write vs hybrid feeds for celebrity accounts.

## Source

- Issue on the web: https://designgurus.substack.com/p/12-system-design-problems-with-three
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23a136a8e8799c)
