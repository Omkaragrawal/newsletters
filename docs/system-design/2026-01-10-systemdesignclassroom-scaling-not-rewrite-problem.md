---
title: "80% Of The Times, Scaling Is Not a Rewrite Problem"
source: "System Design Classroom"
date: 2026-01-10
topic: system-design
tags: [scalability, monolith, modular-monolith, caching, load-testing, interview-prep]
link: "https://newsletter.systemdesignclassroom.com/p/scaling-is-not-a-rewrite-problem"
gmail_thread: "19ba7e65764eb6ae"
---

## Summary

Raul Junco works through a system design interview question: a revenue-critical monolith falls over at peak traffic, you have 90 days and a rewrite is ruled out. The answer he wants is a staged plan, not "split it into microservices": restate the goal as surviving peak load, then spend month 1 stopping the bleeding with observability and reversible levers, month 2 adding capacity without redesign (modular boundaries, async work, targeted database fixes), and month 3 shrinking blast radius, load testing at peak and writing down the limits. The point of the question is judgment under constraints, not knowledge of patterns.

## Key takeaways

- When a production system fails at peak, the goal is stability and headroom, not elegance: raise peak capacity, shrink blast radius and buy time; a rewrite of a failing system is the fastest way to make it worse.
- Add observability before changing behaviour: p50/p95/p99 latency, error rate per endpoint, query timings, connection pool saturation, CPU and memory; without it every change is a guess.
- Fix the hot path first (checkout, inventory reads, pricing, auth): look for N+1 queries, synchronous downstream calls, unbounded fan-out, lock contention and chatty ORM use.
- Month 1 levers must be quick to roll back: read replicas, cache-aside for hot reads, timeouts and circuit breakers, rate limits on non-critical endpoints, pool sizing, instance sizes and autoscaling policies.
- Make it a modular monolith before reaching for the network: split by domain rather than layer, add explicit interfaces, remove shared global state.
- Move non-blocking work (email, payment callbacks, inventory recalculation, analytics writes) to background workers and return 202 Accepted where possible.
- When adding caches, guard against stampedes with request coalescing or locks and jittered TTLs, and decide explicitly where stale reads are acceptable (never for prices, inventory or payments without thought).
- Load test at 2x peak, not average, and check whether failures degrade or cascade; then document what was fixed, what was deliberately left, known limits and the next extraction candidate.

## Worth learning next

- Practise this exact 90-day answer for a Node.js monolith: which metrics you would add first, which queries you would index, and which jobs you would move to a queue (BullMQ or Kafka).
- Read up on cache stampede protection (single-flight, probabilistic early expiry) and on load-testing tools such as k6 for peak-traffic tests.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/scaling-is-not-a-rewrite-problem
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ba7e65764eb6ae)
