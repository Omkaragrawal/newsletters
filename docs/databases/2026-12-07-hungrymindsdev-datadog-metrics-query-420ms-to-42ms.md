---
title: "How Datadog Cut a Metrics Query From 420ms to 42ms"
source: "Hungry Minds"
date: 2026-12-07
topic: databases
tags: [query-engines, distributed-systems, postgres, observability]
link: "https://hungrymindsdev.substack.com/p/how-datadog-cut-a-metrics-query-from"
gmail_thread: "1a25158722fa75af"
---

## Summary

A weekly engineering digest led by Datadog's work on distributing large metrics queries with Apache DataFusion. Other items include common Postgres mistakes, Marc Brooker on building correct systems software, Shopify's Black Friday traffic peak, Uber's automated stale-feature-flag cleanup, Next.js experimenting with Go route handlers, and a set of articles on MCP, data contracts, mutation testing and Postgres race conditions.

## Key takeaways

- Datadog's biggest metrics queries scan terabytes across millions of time series; high-cardinality tags make group-bys expensive and naive distribution adds network and coordination costs.
- Their approach: take the DataFusion physical plan, insert network boundaries where data must be repartitioned, schedule stages across workers, and stream Arrow record batches instead of materialising each stage.
- Partitioning by both time and series ID lets a hot time range be split across workers; aggregations are the points where pipelines must wait for input.
- A representative query went from about 420 ms on 4 cores to 42 ms on 16 cores (about 2.5x better per core) in a local benchmark; gains come from designing partitioning, aggregation and data movement together.
- Postgres traps called out: connection churn, JSONB rewrites, and long-running transactions.
- Shopify peaked at 13.1 million edge requests per second over BFCM across two CDNs; Uber's AutoClean combined agents, deterministic transforms, CI and human review to remove about 16,000 stale flags.
- Python tip: `zip(..., strict=True)` (3.10+) raises on length mismatch instead of silently truncating.

## Links

### Software engineering articles

- [Scaling metrics queries for AI workloads with Distributed DataFusion](https://www.datadoghq.com/blog/engineering/distributed-datafusion-metrics-queries/) — Datadog explains how it spread Apache DataFusion query plans across machines for large, high-cardinality metrics queries. It covers splitting planning from execution, streaming results between stages, removing a network shuffle and using bitmaps to cut grouping costs.
- [Building Correct Systems Software](https://brooker.co.za/blog/2026/11/30/correctness.html) — Marc Brooker uses a distributed lease (lock) client as a worked example of shipping reliable systems code. He walks through mutual-exclusion API design, Rust for memory safety, formal proofs with Aeneas, model checking with Veil, and testing, while admitting bug-free code stays out of reach.
- [The Postgres mistakes we all still make](https://neon.com/blog/postgres-mistakes-we-all-still-make) — Five common Postgres mistakes, each with a detection query and a fix: a new connection per request instead of a pool, JSONB updates that bloat tables, transactions held open across external API calls, bulk DELETE instead of partitioning, and unused indexes that slow writes.
- [Build end-to-end ML workflows with Genie Code](https://www.databricks.com/blog/build-end-end-ml-workflows-genie-code) — Databricks shows its natural-language assistant taking a loan-default model from feature prep and training to a serving endpoint, scheduled retraining and monitoring, framed as crawl, walk and run stages.
- [Meta Long Memory Search Modeling](https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/) — Meta treats a user's long engagement history like an indexed document store and retrieves only the relevant events for ads ranking, borrowing RAG ideas. It reports about 1% higher click-through and 1.2% higher conversion with lower compute.
- [Native Languages in Next.js](https://nextjs.org/blog/native-languages-in-nextjs) — Next.js 16.5 adds experimental Go support through `route.go` and `proxy.go` App Router files and begins rewriting the `next start` server in Go. Rust and other native languages are planned later.
- [How Far Behind Are Open-Weight Models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) — Sebastian Raschka measures, in days, how long open-weight LLMs took to reach earlier proprietary scores on a common index. Major open releases usually trailed by two to six months at launch.
- [How Unblocked Runs Search, Reranking, and Agent Queries on MongoDB](https://www.mongodb.com/company/blog/innovation/how-unblocked-runs-search-reranking-agent-queries-on-mongodb) — Unblocked, a context layer for coding agents, combines MongoDB Atlas Search, structured filters, agent-written aggregation pipelines and Voyage AI reranking to pull the right engineering context with fewer model calls.

### More articles

- [I built a shared pixel canvas with Laravel Rust](https://freek.dev/3255-i-built-a-shared-pixel-canvas-with-laravel-rust) — Freek Van der Herten builds Dots, a 500x500 shared drawing canvas that keeps state in memory across requests, which a classic PHP request/response app cannot do. It snapshots to object storage every few seconds and pushes updates over WebSockets.
- [Data Contracts](https://martinfowler.com/articles/data-contracts.html) — Applies API-design thinking to datasets: a machine-readable, verifiable contract covering schema, quality, ownership, SLAs and terms of use, based on the Open Data Contract Standard. It argues this is what makes data safe for both people and AI agents to consume.
- [MCP Explained Simply: It's Just JSON-RPC Over HTTP](https://lukasniessen.medium.com/mcp-explained-simply-its-just-json-rpc-over-http-789f40a81abc) — Walks through the Model Context Protocol on the wire: one endpoint, JSON-RPC 2.0 messages, `tools/list` and `tools/call`, optional streaming, and the move to a stateless design without session IDs.
- [Temporary credentials travel with requests](https://www.tigrisdata.com/blog/temp-creds/) — Tigris describes short-lived, bucket-scoped object storage credentials whose sealed permissions travel inside the session token, so they work in every region immediately. The trade-off is that a minted credential cannot be revoked before it expires.
- [Lobotomizing My Agent](https://joshtronic.com/2026/11/29/lobotomizing-my-agent/) — Josh Sherman explains why he is rebuilding his personal automation agent from scratch, favouring simple context engineering, measured evaluation over intuition, and careful dataset handling.
- [Code-driven AI illustrations are more useful than images from dedicated image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) — Simon Willison argues that recent LLMs are good enough at visual design that asking them for SVG or HTML gives editable, reusable illustrations, unlike flat images from image models.
- [Killed any mutants lately?](https://entropicthoughts.com/killed-any-mutants-recently) — Uses a small expense-splitting script to show that high branch coverage can still miss bugs, and argues mutation coverage (how many injected bugs your tests catch) is a far better signal of test quality.
- [SSA from Bytecode: Imperative Pearl](https://bernsteinbear.com/blog/ssa-bytecode/) — Max Bernstein shows how ZJIT turns CRuby's stack-based YARV bytecode into SSA form by running an abstract interpreter whose stack holds SSA values instead of runtime values.
- [The art of sending less: reducing mobile API payloads without breaking clients](https://engineering.grab.com/art-of-sending-less) — Grab normalised repeated size options and add-ons in merchant-menu responses into shared pools, cutting average response bytes by about 20%. Clients rebuild the old model so app code stays unchanged, with a fallback if parsing fails.
- [Declarative Event Streaming on Kubernetes at a Billion Events a Day](https://engineering.zalando.com/posts/2026/12/fabric-event-streams.html) — Eight years of Zalando's Fabric Event Streams: a Kubernetes-native platform split into control, data and state planes, with disposable connector pods, state kept at the source, dead-lettering and lessons on ownership.
- [Race conditions in serverless apps: fix them in Postgres](https://www.prisma.io/blog/race-conditions-in-serverless-apps) — Explains why serverless apps oversell stock or double-book, then gives four Postgres fixes with SQL and Prisma ORM code: atomic conditional updates, `SELECT ... FOR UPDATE`, version columns for optimistic concurrency, and unique or exclusion constraints.
- [Runbooks rot. Your agent's skills will too.](https://incident.io/blog/runbooks-rot-your-agents-skills-will-too) — incident.io argues that agent skills go stale like runbooks and describes a skill-feedback loop that grades how useful each skill was during an incident, so outdated or conflicting instructions get fixed and shared.

### Tech and AI trends

- [Inside Shopify's BFCM war room](https://shopify.engineering/bfcm-war-room) — Shopify's Black Friday Cyber Monday 2026 recap: a peak of 13.1 million requests per second across two CDNs and 18.1 billion dollars in merchant sales, up 24% on the previous year.
- [Uber Autoclean Removes 1 Million Lines of Stale Code and 16,000 Feature Flags](https://www.infoq.com/news/2026/12/uber-autoclean-flag-cleanup/) — InfoQ describes Uber's AutoClean, which pairs AI agents with PolyglotPiranha structural rewrites, CI repair and an independent CodeCourt validator; only changes that pass every check go to owning teams for human review.
- [Anthropic & OpenAI should release their secret internal models](https://www.dwarkesh.com/p/no-internal-external-gap) — Dwarkesh Patel proposes that labs must publicly deploy a model for a period before using it to build its successor, arguing this improves transparency, alignment testing and pacing.
- [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) — Superlogical dropped the waitlist for Rex, a terminal and multiplexer with a native macOS app, iPhone and iPad clients, and servers for Linux, Windows and FreeBSD, free and without telemetry.
- [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/) — Filippo Valsorda reads the NSA's post-quantum advisory as a hint that 256-bit elliptic curves such as P-256 and Ed25519 may be weaker than assumed, and urges moving to ML-KEM and ML-DSA, with RSA 3072 or P-384 only as stopgaps.
- [Introducing Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) — Amazon's open-weights reasoning model aimed at software engineering and agent workflows, pitched as fast and cheap and topping US open-weight models on several coding benchmarks by Amazon's own numbers.

## Packages and tools

- [Apache DataFusion](https://datafusion.apache.org/) — Rust query engine built on Arrow; Datadog extended it to run distributed metrics query plans across workers. · area: databases-orms
- [Apache Arrow](https://arrow.apache.org/) — Columnar in-memory format; DataFusion workers stream Arrow record batches between stages. · area: databases-orms
- [Substrait](https://substrait.io/) — Cross-engine format for query plans; Datadog's planner emits Substrait logical plans for DataFusion. · area: databases-orms
- [Aeneas](https://github.com/AeneasVerif/aeneas) — Toolchain for formally verifying Rust programs, used in Brooker's lease client example. · area: testing
- [Veil](https://github.com/verse-lab/veil) — Framework for model checking and verifying distributed protocols, used in the same example. · area: testing
- [PostgreSQL](https://www.postgresql.org/) — The database behind the Neon mistakes post and the Prisma race-condition fixes. · area: databases-orms
- [next](https://www.npmjs.com/package/next) — Next.js React framework; 16.5 adds experimental Go route handlers (`route.go`, `proxy.go`) and starts a Go rewrite of `next start`. · area: web-frameworks
- [MongoDB Atlas Search](https://www.mongodb.com/products/platform/atlas-search) — Full-text search built into MongoDB Atlas, used by Unblocked for agent retrieval. · area: databases-orms
- [Voyage AI](https://www.voyageai.com/) — Embedding and reranking models; Unblocked uses its reranker to order retrieved context. · area: ai-llm
- [Databricks Genie Code](https://www.databricks.com/blog/build-end-end-ml-workflows-genie-code) — Natural-language assistant on Databricks for building ML pipelines from features to monitoring. · area: ai-llm
- [Laravel](https://laravel.com/) — PHP framework; the Laravel Rust runtime keeps app memory alive between requests, enabling the shared canvas demo. · area: web-frameworks
- [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/) — Open spec for machine-readable data contracts covering schema, quality and SLAs. · area: data-validation
- [Model Context Protocol](https://modelcontextprotocol.io/) — JSON-RPC based protocol for exposing tools to AI agents; now stateless. · area: ai-llm
- [Tigris](https://www.tigrisdata.com/) — S3-compatible object storage; added short-lived, bucket-scoped temporary credentials. · area: devops-infra
- [ZJIT](https://github.com/ruby/ruby) — CRuby's newer JIT compiler that builds an SSA IR from YARV bytecode. · area: runtime
- [Nakadi](https://github.com/zalando/nakadi) — Zalando's event bus, one of the sinks of its Fabric Event Streams platform. · area: messaging-queues
- [prisma](https://www.npmjs.com/package/prisma) — Node.js/TypeScript ORM; the race-condition post shows fixes in Prisma ORM 8. · area: databases-orms
- [Piranha (PolyglotPiranha)](https://github.com/uber/piranha) — Uber's structural code rewriting tool for removing stale feature flags, used inside AutoClean. · area: utilities
- [Rex](https://www.superlogical.com/updates/rex-available-to-everyone) — Terminal and multiplexer with desktop, mobile and server clients; waitlist removed. · area: cli-terminal
- [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) — Open-weights model from Amazon for coding and agent workflows. · area: ai-llm

## Worth learning next

- Postgres connection pooling (PgBouncer / RDS Proxy) for Node.js services to avoid connection churn.
- Handling race conditions with row locks, `SELECT ... FOR UPDATE` and unique constraints instead of app-level checks.
- MCP's wire protocol (JSON-RPC over HTTP) for building tool servers.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/how-datadog-cut-a-metrics-query-from
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25158722fa75af)
