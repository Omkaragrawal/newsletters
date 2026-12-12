---
title: "MUST-KNOW Concurrency Concepts for System Design Interviews"
source: "System Design From Scratch"
date: 2026-10-18
topic: backend-apis
tags: [concurrency, threads, locking, deadlocks, thread-pools, system-design-interview]
link: "https://systemdesignfromscratch.org/p/must-know-concurrency-concepts-for"
gmail_thread: "1a14e91fe8553241"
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

## Links

- [getAheadWithMe: LowLevelDesign/Concurrency](https://github.com/msdeep14/getAheadWithMe/tree/main/LowLevelDesign/Concurrency) — The author's companion repository of Java samples for every concept in the post. (not read: failed)
- [java.lang.Process (Java SE 5 API)](https://docs.oracle.com/javase/1.5.0/docs/api/java/lang/Process.html) — API docs for the class representing an operating-system process, cited in the processes vs threads section. (not read: failed)
- [Java Virtual Threads (InfoQ)](https://www.infoq.com/articles/java-virtual-threads/) — Explains virtual threads as lightweight Java threads whose stacks live on the heap and mount on carrier OS threads only while running, keeping thread-per-request code scalable for I/O-bound work and making thread pooling unnecessary.
- [ThreadSafeSingleton.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/practice/threadsafesingleton/ThreadSafeSingleton.java) — Sample of a singleton made safe for concurrent first access. (summary from the article)
- [Banker's algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Banker%27s_algorithm) — Dijkstra's deadlock-avoidance algorithm that grants a request only if the system stays in a safe state, which needs each process's maximum demand, current holdings and free resources known in advance.
- [Multilevel Feedback Queue scheduling (GeeksforGeeks)](https://www.geeksforgeeks.org/multilevel-feedback-queue-scheduling-mlfq-cpu-scheduling/) — CPU scheduling where processes move between priority queues by CPU use, demoting heavy jobs and favouring short or I/O-bound ones; cited for how schedulers avoid starvation.
- [SemaphoreImpl.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/semaphoremutex/SemaphoreImpl.java) — Sample contrasting a counting semaphore with a mutex. (summary from the article)
- [VolatileKeywordImpl.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/volatilesample/VolatileKeywordImpl.java) — Sample showing `volatile` fixing visibility of a shared flag. (summary from the article)
- [SynchronizeSample.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/volatilesample/SynchronizeSample.java) — Sample showing `synchronized` for compound updates that `volatile` cannot protect. (summary from the article)
- [LockSample.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/locksample/LockSample.java) — Sample of explicit reentrant locking. (summary from the article)
- [ReadWriteLock.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/locksample/ReadWriteLock.java) — Sample of a read-write lock allowing many readers or one writer. (summary from the article)
- [ConditionSample.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/locksample/ConditionSample.java) — Sample of waiting and signalling with lock conditions. (summary from the article)
- [Concurrent Programming with J2SE 5.0 (Oracle)](https://www.oracle.com/technical-resources/articles/javase/concurrent-programming.html) — Introduction to java.util.concurrent: executors, concurrent collections, atomics, locks and synchronizers such as semaphores, latches and barriers, and why they beat hand-rolled synchronisation.
- [CountDownLatchSample.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/countDownLatchPhaserCyclicBarrier/CountDownLatchSample.java) — Sample of coordinating threads with a countdown latch. (summary from the article)
- [MyBlockingQueue.java (lock and condition)](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/practice/producerconsumer/lockCondition/MyBlockingQueue.java) — Producer-consumer bounded queue built on a lock and conditions. (summary from the article)
- [MyBlockingQueue2.java (wait and notify)](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/practice/producerconsumer/waitNotify/MyBlockingQueue2.java) — The same bounded queue built with wait and notify. (summary from the article)
- [RunnableVsCallable.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/practice/generalPatterns/RunnableVsCallable.java) — Sample comparing tasks with no result and tasks returning a future result. (summary from the article)
- [ExecutorCompletionServiceSample.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/practice/generalPatterns/ExecutorCompletionServiceSample.java) — Sample collecting results in completion order so a slow task does not hold up the rest. (summary from the article)
- [Dining philosophers problem (Wikipedia)](https://en.wikipedia.org/wiki/Dining_philosophers_problem) — The classic shared-fork problem and its solutions, each breaking a deadlock condition: resource ordering, a waiter, limiting seats to n-1, atomic pickup, and Chandy-Misra.
- [DiningPhilosophers.java](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/practice/diningphilosopher/DiningPhilosophers.java) — Sample solution that reverses fork order for one philosopher. (summary from the article)
- [LeetCode concurrency problems](https://leetcode.com/problemset/concurrency/) — LeetCode's Concurrency problem list, nine Easy to Medium multithreading exercises such as Print in Order, Building H2O, The Dining Philosophers and Web Crawler Multithreaded.
- [CareerCup threads interview questions](https://www.careercup.com/page?pid=threads-interview-questions) — Suggested list of threading interview questions; the address now redirects to an unrelated page. (not read: failed)
- [Practice problems folder](https://github.com/msdeep14/getAheadWithMe/blob/main/LowLevelDesign/Concurrency/src/practice) — The repository folder holding all the practice problem solutions. (summary from the article)

## Packages and tools

- [java.util.concurrent](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/package-summary.html) — JDK package of executors, locks, atomics, latches, blocking queues and ForkJoinPool that the whole post is built around. · area: runtime

## Worth learning next

- The Node.js equivalents: event loop, worker_threads, Atomics and SharedArrayBuffer
- Optimistic concurrency control in databases (version columns, compare-and-set updates)
- Poison-message handling and dead-letter topics in Kafka consumers

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/must-know-concurrency-concepts-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14e91fe8553241)
