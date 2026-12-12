---
title: "How Netflix Uses AI Agents for Performance Engineering"
source: "ByteByteGo"
date: 2026-11-03
topic: ai-engineering
tags: [ai-agents, performance, canary-deployment, code-review]
link: "https://blog.bytebytego.com/p/how-netflix-uses-ai-agents-for-performance"
gmail_thread: "1a1a243882edc42a"
---

## Summary

Netflix built an agentic pipeline that reads production profiler output, finds performance anti-patterns in application code, and proposes fixes that are verified by tests and canary deployments before a human reviews the PR. Scoping the agent with package-prefix rules kept it from wasting effort on JVM, kernel or third-party frames. Findings are stored in a Git repo of Markdown files, a "Pattern Catalog", that also powers CI checks on new pull requests.

## Key takeaways

- AI-generated code tends to be correct but unaware of runtime context, such as a helper called millions of times per second on a hot path.
- Profilers in all languages share the same model: call stacks with inclusive time and self time, so one pipeline can analyze JVM, Python and Go profiles.
- Real findings: an O(N^2) immutable-map reduction (8.8% CPU), regex sanitization per request (46% CPU, 22x faster with a lookup table), a HashSet allocated per call (47% of heap collections), and a metrics counter looked up per call (66% CPU, fixed by caching the reference).
- Safety pipeline: existing tests, then a canary beside a baseline, then a telemetry report (CPU, p50/p99, allocation rate) judged without an LLM, then a PR with flame graph and canary report for human approval.
- Shift left: CI does a cheap regex/symbol match against the catalog and only then calls an LLM to comment inline on the PR diff.

## Links

- [The Autonomous Performance Agent: A Netflix Production Story](https://p99conf.io/session/the-autonomous-performance-agent-a-netflix-production-story/) — P99 CONF session page for the talk the article is based on. It describes an agent, built by Netflix's AI Platform team, that finds performance problems in live production services, traces them to the code, proposes fixes and checks them with canary deployments, and what made it reliable enough to act with little supervision.

## Packages and tools

- [async-profiler](https://github.com/async-profiler/async-profiler) — Low-overhead JVM sampling profiler for CPU, allocations and lock contention, one of the profile sources the pipeline reads. · area: observability
- [JDK Flight Recorder](https://docs.oracle.com/en/java/java-components/jdk-mission-control/) — Built-in JVM event recorder that captures execution traces, allocation rates and lock contention. · area: observability
- [py-spy](https://github.com/benfred/py-spy) — Sampling profiler that attaches to live Python processes with low overhead. · area: observability
- [pprof](https://github.com/google/pprof) — Go's profiling tool for CPU, heap, goroutine and block contention profiles. · area: observability
- [Guava](https://github.com/google/guava) — Google's Java core library; repeatedly rebuilding its ImmutableMap inside a stream reduction caused the O(N^2) bug that wasted 8.8% of CPU. · area: utilities

## Worth learning next

- Profiling Node.js services with flame graphs (0x or clinic.js) to find hot-path allocations and regex costs.
- Canary analysis on Kubernetes (Argo Rollouts or Flagger) comparing p99 latency and CPU against a baseline.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-netflix-uses-ai-agents-for-performance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a243882edc42a)
