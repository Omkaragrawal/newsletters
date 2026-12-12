---
title: "Day 90: Post-Mortem & Future - What Breaks Next, and Discord's Move to Rust"
source: "Build Discord With Java"
date: 2026-11-30
topic: backend-apis
tags: [garbage-collection, performance, jvm, rust, caching]
link: "https://javatsc.substack.com/p/day-90-post-mortem-and-future-what"
gmail_thread: "1a22d33e2761e596"
---

## Summary

The final lesson of a build-Discord-in-Java course revisits why Discord rewrote its Read States service from Go to Rust: a huge, constantly-churning live cache made the garbage collector cause latency spikes every couple of minutes. The author reproduces the shape on the JVM and shows that changing data representation (primitive arrays instead of millions of objects) cuts GC time 50-79x, while arguing that a language rewrite is justified only for a measured, isolated hot path.

## Key takeaways

- Discord's Read States service saw 10-40 ms latency spikes roughly every two minutes because the GC had to trace millions of live cache entries.
- On G1, 5M boxed entries cost 645-873 ms cumulative GC time versus 11-14 ms for the same data in four primitive arrays: a tracing GC's cost scales with the live reference graph, not bytes.
- Packing data in primitive arrays is the same trick Cassandra caches, Lucene postings and Netty buffer pools use.
- Measure GC time via `GarbageCollectorMXBean` deltas rather than wall-clock, and isolate one variable per benchmark.
- Treat GC pause time and old-gen live object count as first-class latency metrics; byte-based heap dashboards hide object-count problems.
- Discord ported one service, not the platform; demand a measured, isolated problem before a language change.

## Links

- [discord-flux-p: day90](https://github.com/sysdr/discord-flux-p/tree/main/day90) — Companion code for the lesson: naive (object-per-entry) and packed (four primitive arrays) read-state stores, a GcPauseMonitor that reads GarbageCollectorMXBean deltas, a benchmark dashboard and a load generator run with -Xmx2g and G1. (not read: failed)

## Packages and tools

- [Rust](https://www.rust-lang.org/) — Systems language whose ownership model frees memory deterministically with no tracing GC; Discord rewrote its Read States service from Go to Rust. · area: runtime
- [Go](https://go.dev/) — The garbage-collected language the original Read States service was written in. · area: runtime
- [jstat](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jstat.html) — JDK command-line GC statistics tool; `jstat -gcutil` reads the same counters as GarbageCollectorMXBean. · area: observability
- [ZGC](https://openjdk.org/projects/zgc/) — Low-pause JVM collector suggested in the homework as an alternative to G1 for the naive benchmark. · area: runtime
- [Shenandoah GC](https://openjdk.org/projects/shenandoah/) — Another low-pause JVM collector the homework asks you to compare against the packed representation. · area: runtime
- [Apache Cassandra](https://cassandra.apache.org/) — Database cited for building its internal caches on primitive arrays and manual layout to avoid GC pressure. · area: databases-orms
- [Apache Lucene](https://lucene.apache.org/) — Search library whose postings lists use the same packed-primitive approach. · area: databases-orms
- [Netty](https://netty.io/) — Java network framework whose buffer pools are cited as another example of avoiding object graphs. · area: http-networking
- [OpenJDK](https://openjdk.org/) — The open-source Java platform; the labs need a JDK (Java 21+ for the Discord course, JDK 25 for TicketFlow), not just a JRE. · area: runtime
- [Apache Maven](https://maven.apache.org/) — Java build and dependency tool (3.9+) that the setup and build scripts call. · area: build-tooling
- [JUnit](https://junit.org/) — Java unit-testing framework; the lesson's verify script runs a JUnit suite. · area: testing
- [curl](https://curl.se/) — Command-line HTTP client used by the verification script. · area: cli-terminal
- [Python](https://www.python.org/) — python3 is used by the lesson's verification script. · area: runtime

## Worth learning next

- V8 garbage collection in Node.js: large in-memory caches, `--max-old-space-size`, and typed arrays/Buffers to reduce GC pressure.
- Measuring GC pauses in Node.js with `perf_hooks` and `--trace-gc`.

## Source

- Issue on the web: https://javatsc.substack.com/p/day-90-post-mortem-and-future-what
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22d33e2761e596)
