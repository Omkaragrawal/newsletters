---
title: "Why Your API Is Slow Even When Your Servers Look Healthy"
source: "System Design Nuggets"
date: 2026-12-06
topic: system-design
tags: [latency, queueing-theory, performance, observability]
link: "https://designgurus.substack.com/p/your-cpu-is-at-20-but-your-api-is"
gmail_thread: "1a24c97720531893"
---

## Summary

A debugging guide for the classic case of high API latency with low CPU. Its core idea is that latency is service time plus wait time, and low CPU means requests are waiting on something: a dependency, a pool, a lock, a queue. It uses Little's Law and basic queueing theory to explain why small dependency slowdowns turn into outages, and starts a method for locating the wait from the shape of the latency distribution. (The email cuts off before the list of 12 root causes.)

## Key takeaways

- CPU utilisation only reflects time spent computing; a request blocked on a DB call for 900 ms adds nothing to CPU, so dashboards look idle while users wait.
- Little's Law: concurrency = throughput x latency. At 500 rps, latency rising from 200 ms to 2 s raises in-flight requests from 100 to 1,000, exceeding a 200-thread pool and causing further queueing.
- Separate utilisation (how busy) from saturation (how much work is waiting): watch pool wait time, queue depth and rejection counts, not just CPU/memory/network.
- Queue wait grows roughly as u/(1-u): multiplier 1 at 50%, 9 at 90%, 19 at 95%, 99 at 99%, so problems appear suddenly near the limit.
- Read latency shape: everything slower by a constant points to an added dependency or hop; fine median with bad tail points to queues, locks, GC pauses or one bad instance; latency climbing with load means queueing; plateaus at round numbers (5 s, 30 s) reveal a timeout.
- Causes it covers include connection-pool exhaustion, thread starvation, missing timeouts, lock contention, container CPU throttling, single-thread saturation, GC, DNS/network overhead and uneven load balancing.

## Links

- [Why Your API Is Slow Even When Your Servers Look Healthy](https://designgurus.substack.com/p/your-cpu-is-at-20-but-your-api-is) — The article itself, which has no outbound links. The free part explains latency as service time plus wait time, Little's Law, utilisation versus saturation and why queue wait explodes near full load, then starts on reading the shape of the latency curve; the 12 root causes are for paid subscribers.

## Worth learning next

- Node.js event-loop lag and libuv threadpool saturation as "low CPU, high latency" causes.
- Instrumenting DB connection pool wait time and Kubernetes CPU throttling metrics.
- Setting timeouts and concurrency limits on outbound HTTP calls.

## Source

- Issue on the web: https://designgurus.substack.com/p/your-cpu-is-at-20-but-your-api-is
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24c97720531893)
