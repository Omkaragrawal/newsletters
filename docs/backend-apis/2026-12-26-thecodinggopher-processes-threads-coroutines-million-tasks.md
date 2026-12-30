---
title: "How One Server Runs a Million Tasks at Once"
source: "The Coding Gopher"
date: 2026-12-26
topic: backend-apis
tags: [concurrency, threads, context-switching, event-loop, scheduling, performance]
link: "https://thecodinggopher.substack.com/p/processes-vs-threads-vs-coroutines"
gmail_thread: "1a2af38b11b2109b"
---

## Summary

An explainer on the three units of execution a backend server uses to multiplex thousands of tasks onto a few CPU cores: processes, OS threads and coroutines (goroutines, async tasks, virtual threads, BEAM processes). It starts from the hardware cost of a context switch (a kernel trap and, for processes, a page-table swap that empties the TLB), then explains what each unit is good at, why thread-per-request hits the C10K wall, and how coroutines scale to millions of tasks with user-space scheduling over epoll/kqueue/io_uring. It closes with how modern runtimes stack all three with work-stealing, a decision guide, and three pitfalls.

## Key takeaways

- Never run blocking or CPU-heavy work inside a coroutine or a Node.js handler: it freezes the OS carrier thread and stalls every task queued on it; offload it to a dedicated blocking pool (spawn_blocking in Tokio, worker threads in Node).
- The cost of a switch comes down to two questions: does it trap into the kernel, and does it swap the address space? Process switches do both (new CR3, cold TLB), thread switches only trap, and coroutine switches do neither (about 20 to 150 ns in user space).
- Thread-per-request breaks around 10,000 connections because Linux reserves 1 to 8 MB of stack per thread (20,000 idle WebSockets reserve 20 to 160 GB of virtual stack) and the kernel scheduler thrashes caches as threads sleep and wake.
- Coroutines scale because a goroutine starts at about 2 KB of growable stack and a Rust async task compiles to a state machine of a few hundred bytes, while an M:N scheduler parks a task on an I/O wait and runs the next one on the same thread.
- Pick by workload: processes for untrusted code and crash isolation, a fixed pool of threads equal to core count for pure CPU work (coroutines add nothing there), coroutines or event loops for I/O-bound services like gateways, chat servers and proxies.
- Production runtimes combine all three: several processes or containers for fault isolation, one OS thread per core (GOMAXPROCS, Tokio workers), and per-thread coroutine queues with work-stealing to keep every core busy.
- Stackful coroutines (Go, Java virtual threads) keep normal-looking functions; stackless ones (Rust, C#, JavaScript) avoid stacks but split the language into sync and async ("function colouring"). False sharing on a 64-byte cache line can waste bandwidth even with no locks.

## Links

- [How One Server Runs a Million Tasks at Once](https://thecodinggopher.substack.com/p/processes-vs-threads-vs-coroutines) — The post itself, with the diagrams the email text refers to and a comparison table of the three units. (not read: from issue text)

## Packages and tools

- [Go](https://go.dev/) — Goroutines on an M:N scheduler with growable 2 KB stacks; GOMAXPROCS sets the OS thread count. · area: runtime
- [Tokio](https://tokio.rs/) — Rust async runtime with one worker thread per core, work-stealing and spawn_blocking for blocking work. · area: runtime
- [io_uring (liburing)](https://github.com/axboe/liburing) — Linux asynchronous I/O interface, one of the event sources (with epoll, kqueue and IOCP) that coroutine runtimes park tasks on. · area: runtime

## Worth learning next

- Node.js event loop phases and the libuv thread pool: which calls (fs, dns.lookup, crypto) block it and how worker_threads offload CPU work.
- Java virtual threads or Go goroutines compared with Node.js async/await for the same I/O-heavy service.
- Measuring event-loop lag and context-switch rates in production (perf, `monitorEventLoopDelay`).

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/processes-vs-threads-vs-coroutines
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2af38b11b2109b)
