---
title: "Day 80: Push Notifications - Queuing for a Server You Don't Control"
source: "Build Discord With Java"
date: 2026-10-23
topic: backend-apis
tags: [notifications, rate-limiting, token-bucket, retries, bounded-queues]
link: "https://javatsc.substack.com/p/day-80-push-notifications-queuing"
---

## Summary

This lesson of the Discord-in-Java course covers sending push notifications through APNs and FCM, where the hardest limit is the provider's rate limit rather than anything in your own system. Sending the push inline on the request thread lets a slow provider park every worker thread and hurt online users too. Firing asynchronously with naive immediate retries turns a burst into a 429 storm: in the author's test, 60 pushes against a 10 requests-per-second stub produced 236 requests, 199 of them 429s, and 23 dead-lettered jobs. The fix is a bounded dispatch queue, a small fixed worker pool and a client-side token bucket that paces sends to the provider's limit.

## Key takeaways

- Take external calls off the request path: the gateway only validates and enqueues a job onto a bounded queue that rejects when full.
- Use a small fixed pool of platform threads, not a virtual thread per job; the limit is how much the provider tolerates, not how many threads you can afford.
- Reuse the token bucket as a self-throttle that blocks and waits, rather than as an admission check that rejects.
- Classify outcomes three ways: delivered, retriable (429, transient errors) and permanent (APNs 410 Gone, FCM 404), and stop sending to dead tokens instead of retrying them.
- Make dead-lettering visible and countable; a silently dropped notification becomes an unexplainable support ticket.
- Monitor the 429 rate under normal traffic, dead letters by reason, queue rejections and device-token removal spikes, since each points to a different cause.

## Worth learning next

- Client-side rate limiting for third-party APIs in Node.js (bottleneck-style limiters, token buckets)
- Retry with backoff and jitter, and how retries amplify load on an overloaded dependency
- Building a persistent dead-letter queue with Kafka for failed notification jobs
