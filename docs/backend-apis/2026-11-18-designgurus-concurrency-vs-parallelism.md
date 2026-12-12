---
title: "Concurrency vs Parallelism Explained: The Difference Every Backend Engineer Should Know"
source: "System Design Nuggets"
date: 2026-11-18
topic: backend-apis
tags: [concurrency, parallelism, threads, event-loop, context-switching]
link: "https://designgurus.substack.com/p/concurrency-vs-parallelism-explained"
gmail_thread: "1a1ef795e1c2ef18"
---

## Summary

A ground-up explainer of concurrency (how a program is structured to make progress on many tasks) versus parallelism (how many computations execute at the same instant). The email covers definitions, the four combinations, and the machinery underneath (processes, threads, the scheduler, context switching, caches) before it is truncated; the full post goes on to event loops, Amdahl's law and language comparisons including Node.js.

## Key takeaways

- Concurrency is about composition (dealing with many things at once); parallelism is about simultaneity (doing many things at once) and needs parallel hardware.
- They are independent: a single-threaded event loop is concurrent but not parallel; splitting an array across cores is parallel with little concurrency logic; most web services are both.
- Pick the tool by workload: I/O-bound work (waiting on DBs/networks) benefits from concurrency models like event loops; CPU-bound work needs parallelism. Threads won't speed up an I/O-bound server much, and an event loop makes CPU-bound work worse.
- Processes are isolated and heavier; threads share memory, which makes communication cheap and is the source of most concurrency bugs. Thread stacks reserve roughly 1-8 MB each.
- Context switches cost microseconds plus cache disruption; too many threads per core means time spent switching instead of working.

## Links

- [Concurrency vs Parallelism Explained: The Difference Every Backend Engineer Should Know](https://designgurus.substack.com/p/concurrency-vs-parallelism-explained) — The post itself. The free part covers the definitions, the four combinations and the hardware and OS machinery underneath; concurrency models, Amdahl's law, language comparisons and interview advice are for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [Node.js](https://nodejs.org/) — JavaScript runtime; the example of a single-threaded event loop that is concurrent but not parallel · area: runtime
- [Python](https://www.python.org/) — Language whose Global Interpreter Lock limits CPU parallelism across threads · area: runtime
- [Go](https://go.dev/) — Language whose goroutines are cited as a lightweight concurrency model · area: runtime
- [Java](https://dev.java/) — Language cited for its OS-thread based concurrency · area: runtime

## Worth learning next

- Node.js event loop phases and when to move CPU-bound work to worker_threads or separate processes.
- Amdahl's law applied to scaling Node.js services horizontally.

## Source

- Issue on the web: https://designgurus.substack.com/p/concurrency-vs-parallelism-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ef795e1c2ef18)
