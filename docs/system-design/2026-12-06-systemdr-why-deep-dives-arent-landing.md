---
title: "Why Your Deep Dives Aren't Landing"
source: "System Design Roadmap"
date: 2026-12-06
topic: system-design
tags: [system-design-interview, trade-offs, retries, monitoring]
link: "https://systemdr.systemdrd.com/p/why-your-deep-dives-arent-landing-fe6"
gmail_thread: "1a2496856a5467b4"
---

## Summary

Interview advice on the deep-dive part of a system design round. Candidates tend to go deep on the part they know best instead of the part that is hardest to get right, and interviewers notice within the first minute or two. The post shows how to find the hard part, how to pivot mid-answer, and a four-part shape for a deep dive that lands.

## Key takeaways

- Go deep on the component with no obvious standard answer, not the one you are comfortable with: for a chat app that is delivery semantics under failure, for payments it is idempotency and near exactly-once under network failure, for ride dispatch it is geospatial index updates at driver-update frequency.
- Before the deep dive, list the three non-obvious components in your design and pick the hardest; any "the infrastructure handles that" answer is a sign the interviewer wants you there.
- If you drift, name the pivot out loud ("I want to address the harder problem: delivery when the recipient is offline") — it reads as scoping discipline, not confusion.
- A landing deep dive has four parts: a precisely named failure scenario, two or three concrete approaches with trade-offs, a recommendation with a reason, and a monitoring signal.
- Worked example: exponential backoff from 10 seconds to a 1-hour cap with about 20% jitter, and alert on growing dead-letter-queue depth as the leading sign retries are failing.

## Links

- [Why Your Deep Dives Aren't Landing](https://systemdr.systemdrd.com/p/why-your-deep-dives-arent-landing-fe6) — The post itself; it has no outbound content links, only the advice above and a pitch for the author's paid cohort.

## Worth learning next

- Visibility timeouts and dead-letter queues in SQS or Kafka consumer retry topics.
- Idempotency keys and exactly-once approximations for payment APIs.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/why-your-deep-dives-arent-landing-fe6
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2496856a5467b4)
