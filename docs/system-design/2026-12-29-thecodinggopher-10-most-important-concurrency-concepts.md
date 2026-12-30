---
title: "We Added 2,000,000 Times and Got 1,020,433"
source: "The Coding Gopher"
date: 2026-12-29
topic: system-design
tags: [concurrency, race-conditions, event-loop, backpressure, system-design-interview]
link: "https://thecodinggopher.substack.com/p/10-most-important-concurrency-concepts"
gmail_thread: "1a2beabb3e494161"
---

## Summary

Part 4 of The System Design Field Guide: the ten concurrency ideas behind almost every concurrency bug and tool, opening with two threads each doing `count++` a million times and getting 1,020,433 instead of 2,000,000 with no error. It covers concurrency versus parallelism, race conditions and check-then-act, critical sections and mutexes, deadlocks and the Coffman conditions, atomics and compare-and-swap, memory visibility and happens-before, semaphores and condition variables, thread pools with bounded queues, async I/O and event loops, and message passing with immutability. Course-sale slots in the email are left out.

## Key takeaways

- Any read-modify-write on shared data is a race unless made atomic: `count++` is load, add, store, and interleaving loses updates silently. Check-then-act (`if not exists: create`) is the same bug in disguise.
- Never block the event loop: Node.js and asyncio run many tasks on one thread that yields at each `await` while the OS (epoll, io_uring) waits on I/O, so one CPU-heavy function or synchronous file read stalls every other request on that thread.
- Deadlocks need all four Coffman conditions (mutual exclusion, hold and wait, no preemption, circular wait); a global lock order removes the cycle, `tryLock` timeouts are the fallback, and databases detect the cycle and abort one transaction.
- Compare-and-swap ("set to 42 only if still 41", retry on failure) underlies Java's `AtomicInteger` and Go's `atomic.AddInt64`; it beats a lock under light contention but covers only one memory location.
- Without a lock or atomic, another core may see a write late or out of order (compiler reordering, per-core caches and store buffers); rely on the language memory model's happens-before rules (lock release before next acquire, `volatile`, `std::atomic`).
- Keep critical sections small, since everything inside is serialised and caps scalability; use a semaphore of N to cap concurrent DB connections, and re-check a condition variable's condition in a loop because wakeups can be spurious.
- Thread-per-task is costly (each OS thread reserves roughly 1 to 8 MB of stack and costs context switches); a fixed pool pulling from a bounded queue gives backpressure, making producers wait instead of exhausting memory.
- The easiest race to fix is one that can't happen: give each piece of state a single owner via message passing (Go channels, Erlang/Akka actors, queues between stages) and share only immutable data.

## Links

- 12-week interview plan — Full article version of an earlier outline: free readings, 32 problems and a weekly test. (not read: from issue text; redirect-only link)
- The System Design Field Guide, all parts in order — Index of the series; the next part (January 16) covers the 10 most important networking concepts for backend engineers. (not read: from issue text; redirect-only link)

## Packages and tools

- [Tokio](https://tokio.rs/) — Rust async runtime running an event loop on a small pool of threads, one per core by default. · area: runtime
- [Akka](https://akka.io/) — Actor-model toolkit for message-passing concurrency on the JVM. · area: utilities

## Worth learning next

- Node.js worker_threads and offloading CPU-heavy work so the event loop stays responsive; measure event-loop lag with `perf_hooks.monitorEventLoopDelay`.
- Atomics and SharedArrayBuffer in Node.js for the rare cases you share memory between workers.
- Database-level races (lost updates, check-then-act) and how row locks, `SELECT ... FOR UPDATE` and optimistic version checks map onto these ideas.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/10-most-important-concurrency-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2beabb3e494161)
