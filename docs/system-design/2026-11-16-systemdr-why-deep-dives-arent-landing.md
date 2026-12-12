---
title: "Why Your Deep Dives Aren't Landing"
source: "System Design Interview Roadmap"
date: 2026-11-16
topic: system-design
tags: [system-design-interview, retries, idempotency, backoff, interview-prep]
link: "https://systemdr.systemdrd.com/p/why-your-deep-dives-arent-landing"
gmail_thread: "1a1e269ac357114b"
---

## Summary

Advice for the deep-dive phase of a system design interview: candidates tend to go deep on the component they know best rather than the genuinely hard one. The piece lists the hard part of several classic questions, explains how to spot and pivot to it, and gives a four-part structure for a deep dive that lands.

## Key takeaways

- The hard part is the one with no obvious standard answer: delivery under failure for chat, pre-warming edge caches for video, idempotency on dropped requests for payments, a geo index that keeps up with driver updates for dispatch.
- Before the deep dive, name the three places where the answer is not obvious and pick the hardest.
- "That's handled by the infrastructure" is a red flag; it is usually what the interviewer wants opened up.
- If you drift into comfortable ground, say so and redirect; that shows scoping skill.
- Four-part deep dive: precise problem statement, two or three options with costs, a recommendation with a reason, and a signal to monitor.
- Worked example: exponential backoff from 10 s doubling to a 1 h cap with about 20% jitter, and alert on growing dead-letter queue depth.

## Links

- [Why Your Deep Dives Aren't Landing](https://systemdr.systemdrd.com/p/why-your-deep-dives-arent-landing) — The post itself; it has no outbound reference links. It argues that the deep-dive section tests whether you can find the hard part of a design, gives examples for chat, video streaming, payments and ride dispatch, and lays out a four-part answer shape using retry backoff with jitter and a dead-letter alert as the worked example.

## Worth learning next

- Idempotency keys and retry semantics for payment-style Node.js APIs.
- Visibility timeouts, retries and DLQs in SQS and Kafka consumers.
- Notification system design: fan-out to push, email and SMS without duplicates.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/why-your-deep-dives-arent-landing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e269ac357114b)
