---
title: "How to Approach Any System Design Question"
source: "The Coding Gopher"
date: 2026-11-18
topic: system-design
tags: [system-design-interview, capacity-estimation, framework]
link: "https://thecodinggopher.substack.com/p/how-to-approach-any-system-design-question"
gmail_thread: "1a1efd4058ede32b"
---

## Summary

A short five-step framework for system design interviews, with a worked back-of-the-envelope estimate. The point is that interviews usually go wrong in the first five minutes, when candidates draw boxes before agreeing on requirements. (Much of the email promotes the author's course.)

## Key takeaways

- Five steps in order: requirements (functional and non-functional), estimates, API, high-level design, deep dives.
- Limit scope to two or three core features and say requirements out loud.
- Estimates drive design: 10M photos/day x 2 MB = 20 TB/day, x3 replicas = 60 TB/day, ~22 PB/year, which points to object storage, not the database.
- 1B requests/day / 86,400 s is ~11.6K QPS; round to "about 10K" and move on.
- Define endpoints (e.g. `POST /photos`, `GET /feed?cursor=`) before drawing boxes, then draw the simplest design (LB, stateless app servers, right storage per data type).
- Spend deep-dive time on the one or two parts that break first at the estimated scale (hot keys, fan-out, slow queries).

## Links

- [How to Approach Any System Design Question](https://thecodinggopher.substack.com/p/how-to-approach-any-system-design-question) — The article itself; it has no outbound content links, only promotions for the author's course. It lays out a five-step interview framework (requirements, estimates, API, high-level design, deep dives) and works through a quick storage and QPS estimate to show how the numbers shape the design.

## Worth learning next

- Practise capacity estimates for systems you have built (e.g. webhook ingestion pipelines).
- Fan-out-on-write vs fan-out-on-read for feed designs.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-to-approach-any-system-design-question
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1efd4058ede32b)
