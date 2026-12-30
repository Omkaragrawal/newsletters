---
title: "Your RAG load test needs a better traffic model"
source: "newline (fullstack.io)"
date: 2026-12-24
topic: ai-engineering
tags: [rag, load-testing, latency, performance]
link: "https://www.newline.co/@Dipen/load-test-rag-systems-before-user-traffic-exposes-latency-bottlenecks--1ce588b0"
gmail_thread: "1a2a78a3a95b47ff"
---

## Summary

Argues that a RAG load test which replays one question at a fixed rate makes the latency budget look safer than it is. A realistic traffic model has three parts: the mix of question types taken from logs or tickets, sessions with follow-ups that carry earlier turns into the prompt and real think time between requests, and the knowledge-base inserts, updates and deletes that run while people search. It adds environment rules (production-sized index, similar memory fit and hardware), per-stage timing, and a controlled-retest discipline when tuning a bottleneck.

## Key takeaways

- Replay sessions, not single questions: follow-ups carry earlier turns into the prompt, so input tokens grow with each turn even when the new question is short, and that is where latency hides.
- Run knowledge-base writes during the test at your real query-to-update ratio; a read-only run leaves out the contention between search and indexing.
- If the test index fits in memory and the production index does not, you are measuring a different system; keep index size and hardware close to production.
- Set think time from observed sessions; too short a pause makes N simulated users push harder than N real ones and overloads the queues.
- During slowdowns, check whether retrieval starts returning different material, so the launch decision covers answer quality as well as speed.
- When tuning a bottleneck, keep dataset, traffic mix and environment fixed and change one setting; refreshing the index at the same time turns the retest into a new baseline.

## Links

- [Load test RAG systems before user traffic exposes latency bottlenecks](https://www.newline.co/@Dipen/load-test-rag-systems-before-user-traffic-exposes-latency-bottlenecks--1ce588b0) — The full newline article, which goes on to what to measure during the replay, including a per-stage trace that separates time to first token from total generation time and why a faithful answer can still hide weak retrieval. (not read: from issue text)

## Worth learning next

- Load-testing tools that model sessions and think time (k6 scenarios, Locust user classes) for a Node.js RAG API.
- Per-stage tracing of retrieval, reranking and generation with OpenTelemetry, keeping time to first token separate.

## Source

- Issue on the web: https://www.newline.co/@Dipen/load-test-rag-systems-before-user-traffic-exposes-latency-bottlenecks--1ce588b0
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a78a3a95b47ff)
