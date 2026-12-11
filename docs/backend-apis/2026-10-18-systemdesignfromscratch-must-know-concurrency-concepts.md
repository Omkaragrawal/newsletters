---
title: "MUST-KNOW Concurrency Concepts for System Design Interviews"
source: "System Design From Scratch"
date: 2026-10-18
topic: backend-apis
tags: [concurrency, threads, locking, deadlocks, thread-pools, system-design-interview]
link: "https://systemdesignfromscratch.org/p/must-know-concurrency-concepts-for"
---

## Summary

A set of revision notes on concurrency for low-level design interviews, mostly in Java terms. It starts from processes vs threads (and Java virtual threads), then covers thread safety, deadlock conditions and handling, livelock, starvation, mutex vs semaphore, blocking vs non-blocking I/O, and visibility with `volatile`, atomics and `synchronized`. Later sections go through explicit locks (reentrant, fair, read-write), optimistic vs pessimistic locking, two-phase locking, coordination primitives, executors, futures, ForkJoinPool and SynchronousQueue. It ends with producer-consumer and dining philosophers as practice problems.

## Key takeaways

- Deadlock needs all four Coffman conditions (mutual exclusion, hold and wait, no preemption, circular wait); prevention breaks one of them, avoidance (Banker's algorithm) needs future demands up front, detection resolves by killing or preempting.
- Livelock in practice: a consumer that re-queues a poison message forever. Cap retries per failure type and move the message to a dead-letter queue instead of the same queue.
- `volatile` fixes visibility for flags; counters and compound updates need atomics (`compareAndSet` is optimistic locking) or locks.
- Read-write locks allow many readers or one writer and pay off for read-heavy data; fair locks prevent starvation at some throughput cost.
- Bound concurrency with a pool rather than spawning a thread per task; use completion-ordered processing (CompletionService, CompletableFuture) so one slow future doesn't block collecting the rest.
- Work stealing (ForkJoinPool) lets idle threads take subtasks from the other end of busy threads' deques.
- Dining philosophers is broken by asymmetry: have one philosopher pick up forks in the opposite order to remove circular wait.

## Worth learning next

- The Node.js equivalents: event loop, worker_threads, Atomics and SharedArrayBuffer
- Optimistic concurrency control in databases (version columns, compare-and-set updates)
- Poison-message handling and dead-letter topics in Kafka consumers
