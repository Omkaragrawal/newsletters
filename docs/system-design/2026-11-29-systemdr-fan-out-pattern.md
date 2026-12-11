---
title: "Fan-Out: The Pattern Behind 12 Questions"
source: "System Design Interview Roadmap"
date: 2026-11-29
topic: system-design
tags: [fan-out, news-feed, write-amplification, interview-prep]
link: "https://systemdr.systemdrd.com/p/fan-out-the-pattern-behind-12-questions"
---

## Summary

Fan-out (one write reaching many readers) drives the architecture of many system design questions. The issue contrasts fan-out on write (push) with fan-out on read (pull), explains the hybrid most production feeds use, lists where the pattern appears beyond social feeds, and shows how to defend the choice with scale math.

## Key takeaways

- Fan-out on write pre-builds timelines: fast reads, but N writes per post (write amplification).
- Fan-out on read writes once and merges at query time: cheap writes, O(N x K) reads across followed accounts.
- Hybrid: push for normal users, pull-and-merge for accounts above a named follower threshold (e.g. 1M). Always state the threshold and the mechanism.
- The same choice appears in group chat, multi-channel notifications, ad-exchange bid fan-out, presence updates and CDN invalidation.
- Decide on read:write ratio, fan-out count and acceptable read latency; quantify (e.g. 1M followers x 5K celebrity posts/s = 5 billion writes/s, not viable).

## Worth learning next

- Implementing push fan-out with Kafka consumers writing to Redis timeline caches, and the backpressure that causes.
- Pub/sub delivery for large groups (Redis Streams, Kafka, WebSocket gateways) in Node.js.
