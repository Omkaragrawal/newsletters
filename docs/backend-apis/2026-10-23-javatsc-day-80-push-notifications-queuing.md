---
title: "Day 80: Push Notifications - Queuing for a Server You Don't Control"
source: "Build Discord With Java"
date: 2026-10-23
topic: backend-apis
tags: [notifications, rate-limiting, token-bucket, retries, bounded-queues]
link: "https://javatsc.substack.com/p/day-80-push-notifications-queuing"
gmail_thread: "1a1666f940c0f5cf"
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

## Links

- [discord-flux-p: day80](https://github.com/sysdr/discord-flux-p/tree/main/day80) — Companion code for the lesson: the gateway that only enqueues PushJobs, a bounded dispatch queue, a fixed worker pool paced by a token bucket, hand-rolled APNs and FCM stub servers, a dashboard and a load generator that reproduces the naive versus throttled burst numbers. (not read: failed)

## Packages and tools

- [Apple Push Notification service](https://developer.apple.com/documentation/usernotifications) — Apple's push delivery service; the lesson mirrors its 410 Gone (dead token) and 429 (slow down) semantics. · area: messaging-queues
- [Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging) — Google's push delivery service; 404 NOT_FOUND marks an unregistered token and 429 means throttle. · area: messaging-queues
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the course contrasts against (each lesson opens with a "Spring Boot trap"). · area: web-frameworks
- [OpenJDK](https://openjdk.org/) — The open-source Java platform; the labs need a JDK (Java 21+ for the Discord course, JDK 25 for TicketFlow), not just a JRE. · area: runtime
- [Apache Maven](https://maven.apache.org/) — Java build and dependency tool (3.9+) that the setup and build scripts call. · area: build-tooling
- [JUnit](https://junit.org/) — Java unit-testing framework; the lesson's verify script runs a JUnit suite. · area: testing
- [VisualVM](https://visualvm.github.io/) — JVM monitoring and profiling GUI listed as a prerequisite for watching the worker pool. · area: observability
- [JConsole](https://docs.oracle.com/javase/8/docs/technotes/guides/management/jconsole.html) — JMX console bundled with the JDK, an alternative to VisualVM for the lab. · area: observability
- [curl](https://curl.se/) — Command-line HTTP client used by the verification script. · area: cli-terminal
- [Python](https://www.python.org/) — python3 is used by the lesson's verification script. · area: runtime

## Worth learning next

- Client-side rate limiting for third-party APIs in Node.js (bottleneck-style limiters, token buckets)
- Retry with backoff and jitter, and how retries amplify load on an overloaded dependency
- Building a persistent dead-letter queue with Kafka for failed notification jobs

## Source

- Issue on the web: https://javatsc.substack.com/p/day-80-push-notifications-queuing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1666f940c0f5cf)
