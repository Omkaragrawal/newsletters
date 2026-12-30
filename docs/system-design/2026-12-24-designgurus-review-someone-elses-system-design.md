---
title: "How Senior Engineers Review Someone Else's System Design: A 12-Point Checklist"
source: "System Design Nuggets"
date: 2026-12-24
topic: system-design
tags: [design-review, design-docs, capacity-estimation, system-design]
link: "https://designgurus.substack.com/p/how-senior-engineers-review-someone"
gmail_thread: "1a2a5f2be81a72e0"
---

## Summary

A checklist for reviewing a teammate's design document, built around a loyalty-points service where a missed concurrency case lets customers spend the same points twice from two checkout tabs. The questions fall into four groups: understand the design, walk through it, try to break it, and check that people can live with it. The email carries only the first group (points 1 to 3) before it cuts off; the rest of the checklist (data ownership, failures, rollout, cost, separating blockers from preferences, what a finished review looks like) is on the web post.

## Key takeaways

- Review what is missing, not just what is drawn: the double-spend bug sat in the doc for months because everyone commented on the diagram and nobody asked about concurrent spends or refunds.
- Start by writing the system's purpose in one sentence and sending it to the author; if you disagree on that sentence, you have found the most valuable review comment in five minutes.
- Demand numbers: "high traffic" turned out to be 2 million orders a day, about 23 per second on average and roughly 230 at a 10x dinner peak, which one ordinary database can serve, so the proposed large Kafka cluster needed justifying.
- Size for peaks, not averages, and ask for four figures: peak RPS, data after a year, expected response time and planned growth.
- Keep a list of topics docs usually skip: cancellations, refunds and corrections; deleting a customer's data; existing customers and old data on launch day; abuse such as fake orders; and what the team chose not to build. "Not in this version" is a fine answer if it was deliberate.

## Links

- [How Senior Engineers Review Someone Else's System Design](https://designgurus.substack.com/p/how-senior-engineers-review-someone) — The full post with all 12 points; the email text stops after point 3. (not read: from issue text)

## Worth learning next

- Preventing double-spend in a points or wallet service: conditional updates, reservations and idempotency keys in PostgreSQL.
- Writing design docs with an explicit non-goals and failure-modes section, and back-of-envelope capacity estimates for them.

## Source

- Issue on the web: https://designgurus.substack.com/p/how-senior-engineers-review-someone
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a5f2be81a72e0)
