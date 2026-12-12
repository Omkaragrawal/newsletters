---
title: "How to Scale LLM Inference"
source: "Hungry Minds"
date: 2026-11-23
topic: ai-engineering
tags: [llm-inference, batching, kv-cache, javascript, digest]
link: "https://hungrymindsdev.substack.com/p/how-to-scale-llm-inference"
gmail_thread: "1a2093fa5961670c"
---

## Summary

A weekly digest led by a summary of a guide on high-performance LLM inference: throughput versus latency, batching, continuous batching and prefix caching. The rest of the issue links engineering reads worth knowing about, including Slack's move to a cellular architecture, Zerodha's SQLite-backed blob store, deterministic simulation testing, Yelp moving Cassandra between Kubernetes clusters by moving disks, and GPU inference on AWS Lambda. The weekly coding tip is about `Promise.allSettled()`.

## Key takeaways

- Throughput (total work done) and latency (what one user waits for) are different targets; optimising one does not optimise the other.
- Batching spreads the cost of reading model weights across sequences, but each sequence needs its own KV cache, so big batches and long conversations compete for GPU memory.
- Continuous batching re-plans between decode steps: finished requests leave, waiting ones join if there is room for their prefill and KV cache.
- Prefix caching reuses cached keys/values for shared prompt prefixes (system prompt, repeated document); it only helps when prefixes match exactly and cache space allows.
- Node tip: use `Promise.allSettled()` for independent calls so one failure does not lose the other results, check HTTP status yourself (`fetch` does not reject on 404/500), and add a timeout.
- Other pointers: cell-based architecture limits the blast radius of AZ failures; load tests must match the real key-skew mix, which can hurt lock-heavy systems while helping caches.

## Links

### Software engineering articles

- [High Performance LLM Inference](https://newsletter.systemdesign.one/p/how-to-optimize-llm-inference) — Neo Kim's guide on making LLM serving faster without just buying more GPUs: batching and continuous batching, prefix caching, request scheduling, PagedAttention for KV-cache memory and FlashAttention for attention memory traffic, all framed as a trade between throughput and per-user latency.
- [Slack's migration to a cellular architecture](https://slack.engineering/slacks-migration-to-a-cellular-architecture) — After a 2021 network fault in one availability zone hurt the whole service, Slack moved its critical user-facing services into AZ-aligned cells so traffic can be drained from a failing zone quickly and shifted back safely (originally published 2023).
- [Distributed, High-Performance Blob Storage on SQLite](https://zerodha.tech/blog/high-performance-distributed-blob-storage) — Zerodha explains why it replaced CouchDB and then SSDB with Blobasaur, a Rust blob server that speaks the Redis protocol, shards over SQLite with multi-probe consistent hashing and compresses payloads with zstd.
- [Traffic mix matters](https://brooker.co.za/blog/2026/11/18/workload-mix.html) — Marc Brooker uses simulations to show that the same key skew can wreck throughput in a lock-based database yet help a cache, so a load test is only meaningful if it matches the real workload mix; he favours optimistic concurrency designs such as Aurora DSQL that are less sensitive to it.
- [We Stopped a Railway Migration Three Weeks Out](https://evilmartians.com/chronicles/we-stopped-a-railway-migration-3-weeks-out-how-to-know-to-stop-or-go) — Evil Martians called off moving a production Rails app to Railway after seeing wildly different MySQL import times across hardware, hard limits in managed Postgres HA, weak log retention and no automatic rollback, and list the questions to answer before any platform move.
- [Deterministic Simulation Testing](https://martinfowler.com/articles/deterministic-simulation-testing.html) — Unmesh Joshi shows how replacing clocks, network and storage with simulated, tick-driven components on a single thread makes distributed-system bugs (including gray failures) reproducible, using his Java library Tickloom, and discusses the coding rules this approach demands.
- [Zero-Copy Migration: How Yelp Moved Its Cassandra Fleet Between Kubernetes Clusters](https://engineeringblog.yelp.com/2026/11/zero-copy-cassandra-kubernetes-migration.html) — Yelp moved about 1,000 Cassandra pods to EKS by re-attaching their existing EBS volumes one pod at a time (a "rolling PV transplant" with both operators paused), avoiding data streaming, downtime and data loss, with rollback being a reversed pointer swap.
- [Shipping 100+ PRs to production in a week](https://lethain.com/passing-100-prs-in-a-week) — Will Larson describes reaching 115 merged PRs in a week (170 in a rolling seven days), mostly from an internal cloud agent harness, and the bottlenecks he had to fix: CI/CD, knowledge-base accuracy, issue tracking, orchestration and review speed.

### More articles

- [Sashiko: Lessons from Building an Agentic Code Review System for Linux](https://cloud.google.com/blog/products/application-development/lessons-from-building-sashiko-an-agentic-code-review-system) — Google's open-source Sashiko reviews Linux kernel patches with parallel specialist agent sessions that separate finding bugs from verifying them; it runs about 1,200 reviews a day and the post covers what the team learned about benchmarks and self-review.
- [Stripe Evals for Real-World Coding Agent Performance](https://stripe.dev/blog/stripe-integration-evals-methodology) — Stripe built evals that score coding agents on real integration tasks such as payments and subscriptions, finding they lean on outdated APIs and that a strict all-criteria pass rate is much lower than average scores; its agent plugin cut web searches by about 96%.
- [Running the full server-side Datasette Python app in the browser with service workers and Pyodide](https://simonwillison.net/2026/Nov/17/datasette-lite) — Simon Willison rewrote Datasette Lite so the real server-side Datasette runs in the browser through WebAssembly, Pyodide and a service worker, including plugins and custom SQLite versions selected by URL.
- [Nudeps: bundler-like imports, none of the baggage](https://lea.verou.me/blog/2026/nudeps) — Lea Verou introduces Nudeps, a small build step that vendors npm dependencies and lets browser code import them by bare package name without a bundler, keeping your own source untouched.
- [Maintainers don't need more AI bug reports. They need fixes.](https://github.blog/open-source/maintainers/maintainers-dont-need-more-ai-bug-reports-they-need-fixes) — In GitHub and Microsoft's MDASH pilot, thousands of raw AI security findings were triaged by AI and humans down to 99 verified private reports with suggested fixes for six open-source projects, and more than half are already fixed.
- [Turso Sync: Local-First SQLite with Push and Pull](https://turso.tech/blog/turso-sync-local-first-sqlite-with-push-and-pull) — Turso Sync keeps SQLite writes local and syncs logical changes captured by CDC through explicit push and pull, works offline, and benchmarks well against the older page-based Embedded Replicas.
- [How we're using AI to make Next.js more secure](https://nextjs.org/blog/how-were-using-ai-to-make-nextjs-more-secure) — The Next.js team explains that advisories jumped from 6 in 2024 to 51 in 2026 because AI makes old bugs easier to find (70% are in code over a year old), and describes its bug bounty, security bot, Trail of Bits audit and upgrade tooling.
- [More load is faster: Tuning Postgres read replicas](https://clickhouse.com/blog/tuning-postgres-read-replicas) — ClickHouse found WAL-archive replicas lag most when writes are light, because a WAL segment can wait up to 60 seconds; lowering `archive_timeout` and `wal_retrieve_retry_interval` cuts lag to seconds at some network and CPU cost, and they still prefer this to streaming replication.
- [Before improving a system, decide how you'll measure the result](https://bencane.com/posts/2026-11-18-measure-to-improve) — Benjamin Cane argues for setting a baseline first: end-to-end and per-dependency latency (average and p90), categorised incidents to expose repeat causes, and checking changes against that baseline.
- [Understanding CSS random()](https://piccalil.li/blog/understanding-css-random) — Explains the new CSS `random()` function through jittered side-note rotations, and how its shared seed is scoped by element, property and argument position unless you change it with options like `element-scoped` or `fixed`.

### Tech and AI trends

- [AWS Lambda Now Runs GPU Inference with 48 Concurrent Invocations Sharing One Model per GPU](https://infoq.com/news/2026/11/aws-lambda-gpu-managed-instances) — Lambda Managed Instances can now run Event Functions on G-series GPUs, with up to 48 invocations sharing one loaded model, ready-made vLLM and SGLang images and async timeouts up to 90 minutes; pricing is EC2 On-Demand plus a fee, and early users report slow publishing and no streaming.
- [Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon) — Google's new mid-tier Gemini model sits between Carbon and Hydrogen, with a 1M-token context, lower cost per task than Carbon and top scores on a coding-agent index and several security benchmarks.
- [Pill to treat pancreatic cancer hailed as 'biggest breakthrough in decades'](https://theguardian.com/society/2026/nov/20/pill-pancreatic-cancer-breakthrough-daraxonrasib) — The Guardian reports a trial of daraxonrasib where about 77% of advanced pancreatic cancer patients were alive after a year, well above chemotherapy alone; it is not a cure and more research is needed.
- [Anthropic's Nasdaq debut](https://reuters.com/business/finance/anthropics-historic-debut-put-ais-promise-peril-wall-st-test-2026-11-19) — Reuters covers Anthropic's November 19 IPO, which raised about $81 billion at a valuation near $2 trillion, and the investor debate about an AI bubble around it.
- [Java4Shell: RCE in OpenJDK when processing Base64](https://calif.io/java4shell) — Disclosure of CVE-2026-114938, a heap memory-corruption bug in OpenJDK's AVX-512 Base64 decoder intrinsic on x86-64 (17.0.6 and later) that may allow remote code execution; patch, or disable the intrinsic with `-XX:-UseBASE64Intrinsics` until you can.
- [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis) — The Lean FRO and Mathlib Initiative state that a very large Lean library proving the Riemann Hypothesis matches Mathlib's formal statement and passes several independent proof checkers.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine with continuous batching and paged KV cache; one of the ready-made images for GPU Lambda. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Fast LLM and VLM serving framework, also offered as a GPU Lambda image. · area: ai-llm
- [Blobasaur](https://github.com/iamd3vil/blobasaur) — Zerodha's Rust blob store that speaks the Redis protocol and shards data over SQLite files. · area: databases-orms
- [SQLite](https://sqlite.org) — Embedded SQL database behind Blobasaur, Datasette Lite and Turso Sync. · area: databases-orms
- [Aurora DSQL](https://aws.amazon.com/rds/aurora/dsql/) — AWS's distributed SQL database using optimistic concurrency, cited as less sensitive to workload mix. · area: databases-orms
- [Railway](https://railway.com) — App hosting platform that Evil Martians decided not to migrate to. · area: devops-infra
- [Tickloom](https://github.com/unmeshjoshi/tickloom) — Java library for deterministic simulation of distributed systems with Jepsen-style consistency checks. · area: testing
- [Apache Cassandra](https://cassandra.apache.org) — Wide-column database whose fleet Yelp moved between Kubernetes clusters. · area: databases-orms
- [Amazon EKS](https://aws.amazon.com/eks/) — Managed Kubernetes that Yelp moved Cassandra onto. · area: devops-infra
- [Sashiko](https://github.com/sashiko-dev/sashiko) — Open-source agentic code review system for the Linux kernel and other systems software. · area: ai-llm
- [Datasette](https://datasette.io) — Tool for exploring and publishing SQLite data; Datasette Lite runs it fully in the browser. · area: databases-orms
- [Pyodide](https://pyodide.org) — CPython compiled to WebAssembly, used to run Datasette in the browser. · area: runtime
- [nudeps](https://www.npmjs.com/package/nudeps) — Lightweight build step that vendors npm packages so browsers can import them by bare specifier without a bundler. · area: build-tooling
- [Turso](https://turso.tech) — SQLite-compatible database platform; Turso Sync adds local-first push and pull of logical changes. · area: databases-orms
- [next](https://www.npmjs.com/package/next) — Next.js React framework, which is ramping up AI-assisted security work. · area: web-frameworks
- [PostgreSQL](https://www.postgresql.org) — Relational database whose WAL-based read replicas ClickHouse tuned. · area: databases-orms
- [WAL-G](https://github.com/wal-g/wal-g) — Archival and restore tool for Postgres WAL, tested by ClickHouse as a replica feed. · area: databases-orms
- [AWS Lambda](https://aws.amazon.com/lambda/) — Serverless compute; now supports GPU-backed Event Functions on Managed Instances. · area: devops-infra
- [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon) — Google's new mid-tier model with a 1M-token context, available through the Gemini API. · area: ai-llm
- [OpenJDK](https://openjdk.org) — Java runtime affected by the Java4Shell Base64 decoder vulnerability; patched builds are out. · area: runtime
- [Lean](https://lean-lang.org) — Theorem prover and language used for the formal Riemann Hypothesis proof. · area: utilities
- [Mathlib](https://github.com/leanprover-community/mathlib4) — Lean's community mathematics library that supplied the formal statement. · area: utilities

## Worth learning next

- vLLM-style continuous batching and paged KV cache, and how they affect the latency of an LLM-backed API.
- Cellular architecture for blast-radius isolation on AWS.
- Deterministic simulation testing for distributed backends.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/how-to-scale-llm-inference
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2093fa5961670c)
