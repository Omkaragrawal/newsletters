---
title: "Day 77: Jitter and Backoff - The Randomness Is the Feature, Not a Detail"
source: "Build Discord With Java"
date: 2026-10-11
topic: system-design
tags: [retries, backoff, jitter, thundering-herd, resilience]
link: "https://javatsc.substack.com/p/day-77-jitter-and-backoff-the-randomness"
gmail_thread: "1a128a387283a527"
---

## Summary

The client-side follow-up to Day 76's thundering-herd lesson: why "add exponential backoff" only fixes about a third of a naive reconnect loop. An experiment with 800 clients disconnected at once against a server down for 4 seconds compares no-jitter backoff with full jitter in 100 ms buckets. The email stops at the Reactor/Flux implementation (free preview only).

## Key takeaways

- Three gaps in naive backoff: no randomisation keeps a co-disconnected population synchronised forever, just at a slower beat; the attempt counter isn't reset after a successful reconnect, so a long-stable client waits near the ceiling for a brief blip; and non-retryable failures (expired token, revoked credential, banned) are retried on the same schedule because errors aren't classified.
- Without jitter, the herd reformed at nearly full strength each round (about 400 per bucket, then silence, then 340/460, then 315/485).
- Full jitter (delay uniform in [0, exponential ceiling]) actually started rockier (783, 684 in the first buckets) because some clients keep drawing near-zero delays; AWS's 2015 write-up notes this trade-off.
- Its real value is convergence: attempts decayed steadily (412, 266, ... down to ~55-70 per bucket) because each draw is independent, so the population spreads out a bit more every round.
- Reset backoff state after success, and stop retrying errors that a retry can't fix.

## Links

- [Day 77: Jitter and Backoff](https://javatsc.substack.com/p/day-77-jitter-and-backoff-the-randomness) — The post itself; it cites AWS's 2015 article on exponential backoff and jitter by description only.

## Packages and tools

- [Project Reactor](https://projectreactor.io/) — Reactive library whose Flux-based retry design is the paywalled implementation part. · area: http-networking

## Worth learning next

- Error classification for retries in Node.js clients (retryable vs terminal HTTP/gRPC codes) and resetting backoff on success.
- Full jitter vs decorrelated jitter, and retry budgets.

## Source

- Issue on the web: https://javatsc.substack.com/p/day-77-jitter-and-backoff-the-randomness
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a128a387283a527)
