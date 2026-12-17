---
title: "The CS Concepts That Matter More Now, Not Less"
source: "Cracking the Tech Interview"
date: 2026-12-02
topic: engineering-career
tags: [learning, data-structures, concurrency, networking, career-growth]
link: "https://dglearning.substack.com/p/the-cs-concepts-that-matter-more"
gmail_thread: "1a2344dbf4629e58"
---

## Summary

An essay arguing that AI coding tools raise the value of computer-science fundamentals, because someone has to understand why generated code is wrong, why latency spikes or why reads are inconsistent. It walks through data structures, complexity, operating systems, database internals, networking, concurrency and computer architecture, tying each to problems in AI-integrated backends. It ends with a study method: anchor every concept to a small thing you build or measure.

## Key takeaways

- Big-O matters more around LLM calls: the model call already costs hundreds of milliseconds and money, so an O(n²) pre-processing step per request becomes the incident at scale; AI tools can silently hand you brute-force code.
- Vector indexes are the same idea as B-trees: HNSW, like a B-tree, exists to avoid scanning everything; knowing classic indexing and query planners makes vector stores make sense.
- OS knowledge explains AI-service incidents: OOM-killed model servers, deadlocking async pipelines, file descriptors held by "idle" services.
- Networking basics (TCP connection reuse, HTTP semantics, idempotent retries, DNS caching) are what make streaming model calls, timeouts and rate limits manageable.
- Concurrency bugs (races, deadlocks, thread safety vs async safety) hide in parallel model calls and shared async state and appear only under load.
- Study by building: a small dependency resolver for topological sort, measure your own code against bigger inputs, write a race condition and fix it, read the HTTP spec.

## Links

- [The CS Concepts That Matter More Now, Not Less](https://dglearning.substack.com/p/the-cs-concepts-that-matter-more) — The essay itself, with one section per foundational area and a study plan.

## Worth learning next

- Node.js event loop vs thread pool, and where async code still races.
- HNSW internals compared with B-tree indexes in PostgreSQL (pgvector).

## Source

- Issue on the web: https://dglearning.substack.com/p/the-cs-concepts-that-matter-more
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2344dbf4629e58)
