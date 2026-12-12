---
title: "How D1 Manages Millions Of Databases At The Edge"
source: "Hungry Minds"
date: 2026-10-19
topic: databases
tags: [sqlite, control-plane, edge-computing, multi-tenancy, eventual-consistency, heartbeats]
link: "https://hungrymindsdev.substack.com/p/how-d1-manages-millions-of-databases"
gmail_thread: "1a154ca02c964e61"
---

## Summary

This issue's deep dive covers how Cloudflare's D1, a serverless SQLite database built for millions of small databases, scaled its control plane after 15x growth in live databases and 18x growth in daily active databases in a year. The key idea is to keep central coordination off the query path: routing metadata is cached at the edge in Workers KV, while a central Postgres handles slower lifecycle operations. Heartbeats from each database's Durable Object let the system repair stale state without needing strong consistency. The rest of the issue links to articles on MicroVM sandboxes for agents, a large data-lake migration, Anthropic's in-house source control system, Deno joining Cloudflare, and a tip on TypeScript branded types.

## Key takeaways

- Split the system into a data plane (hot query path, no central dependencies), a control plane (CRUD that can tolerate a single-region component) and background async work (eventually consistent).
- Database creation writes metadata near Postgres but creates the backing Durable Object near the user, avoiding long-distance blocking calls.
- Database-ID to Durable-Object-ID mappings live in Workers KV, so queries route straight to the right object without touching Postgres.
- Each Durable Object sends a heartbeat to Postgres every 30 seconds to learn about deletions and limit changes, so the system heals itself.
- Retrying creation with a fresh Durable Object ID, plus heartbeats that detect orphaned objects, avoids subtle split-brain states.
- Load testing above expected growth showed which components needed work and which uncontended paths did not.
- Coding tip: TypeScript branded types stop different string IDs from being mixed up; keep the casts in a few constructor functions.

## Links

### Food for thought

- [How D1 scales its control plane to millions of databases](https://blog.cloudflare.com/d1-control-plane) — Cloudflare explains how D1 backs each database with one SQLite Durable Object and keeps the query path free of central calls, using idempotent creation with retries, 30-second heartbeats that repair stale state, eventually consistent usage tracking, queued storage-limit updates and ClickHouse-based row-limit enforcement.

### The rabbit hole

- [Building a computer that can pause and resume in milliseconds: Inside the MicroVM architecture behind Managed Agents](https://digitalocean.com/blog/microvm-architecture) — DigitalOcean runs each agent session in its own Firecracker microVM that can pause, resume and fork, with cell-based control planes, host-side Envoy proxies that enforce network policy and inject credentials, and lazily loaded content-addressed disks and memory (ublk, userfaultfd) for sub-200 ms warm restores.
- [The best way to use icons in Web UIs](https://lea.verou.me/blog/2026/icons) — Lea Verou proposes treating icons as CSS tokens: `--icon-*` custom properties inserted through masked pseudo-elements that follow `currentColor`, which she finds more maintainable than inline SVG, sprites or icon fonts, packaged as `@nudeui/icons`.
- [ClangIR and the cost of MLIR](https://maskray.me/blog/clangir-and-the-cost-of-mlir) — MaskRay argues that ClangIR's move into Clang by default locks the project into MLIR through a chain of reasonable steps, with build-time, binary-size and API-churn costs landing on contributors who never chose MLIR.
- [How We Migrated Europe's Largest Data Lake: On Time and Without Turning the Lights Off](https://medium.com/booking-com-development/how-we-migrated-europes-largest-data-lake-on-time-and-without-turning-the-lights-off-61ee8a07db76) — Booking.com moved about 80 to 90 PB from on-prem Hadoop to an S3 and Snowflake platform in sequential waves, dropped about 110 PB of raw data during clean-up, copied intermediate tables so teams could move at their own pace, and built a migration UI and a YAML Airflow wrapper.
- [Making git hooks visible](https://nedbatchelder.com/blog/202610/making_git_hooks_visible) — Ned Batchelder shares two zsh functions: one announces active git hooks when you enter a repo, the other warns when `.pre-commit-config.yaml` exists but the hook is not installed, prompted by an attack that used hooks in a shared checkout.
- [Inside a 1980s filter chip that uses switched capacitors](https://righto.com/2026/10/ML10-switched-capacitor-filter.html) — Ken Shirriff reverse-engineers a Harris version of the MF10 switched-capacitor filter, showing how switched capacitors act as resistors and how op-amp integrators form a state-variable filter.

### Side dishes

- [Speeding up code review with small-change](https://lethain.com/small-changes) — Will Larson describes Imprint's `small-change` experiment, where CI marks PRs as eligible for fast approval if they are under 1,000 lines, have no high-severity bot findings and come from an author experienced in the affected services.
- [Aho-Corasick algorithm for simultaneous substring matching](https://compiler.club/aho-corasick) — Explains how Aho-Corasick builds a trie with suffix and output links via breadth-first traversal and turns it into a DFA to match many patterns in one pass.
- [Packing binary is fun](https://godobject.dev/blog/packing-binary-is-fun-actually) — Describes jBin, a custom binary serialisation format with its own schema language and C and Python code generators, shrinking a small JSON object from 35 to 9 bytes and a larger one from 401 to 80.
- [Bringing Elastically Deterministic Data Loading to TorchTitan with Zephon](https://pytorch.org/blog/bringing-elastically-deterministic-data-loading-to-torchtitan-with-zephon) — PyTorch's Zephon tokenises, packs, shuffles and mixes data inside the training job and produces identical global batches even when training resumes on a different GPU count.
- [Code Review After Code Gets Cheap](https://oreilly.com/radar/code-review-after-code-gets-cheap) — Markus Eisele argues that agent code can pass tests while adding unapproved behaviour, so reviews should demand evidence linking agreed behaviour and blast radius to test assertions, with inspection depth scaled to risk.
- [Perplexity Open-Sources SPACE, a Firecracker MicroVM Sandbox for AI Agents](https://www.perplexity.ai/en-GB/hub/blog/open-sourcing-space) — Perplexity open-sourced the sandbox platform behind its Computer product: each agent workspace is a lightweight VM managed by a central control plane, with network access and credentials handled outside the sandbox.
- [Superoptimizing an FPU emulator](https://purplesyringa.moe/blog/superoptimizing-an-fpu-emulator) — The author brute-forced every formula of up to five operations to find a branch-free way to get the lowest set bit of a float that also handles powers of two.
- [tugz: a new deflate library with three applications](https://nullprogram.com/blog/2026/10/13) — Chris Wellons wrote a public-domain deflate library in C and used it for CRT-free `zip`, `unzip` (with Deflate64) and `gzip` tools for w64devkit on Windows.

### The weekly digest

- [Anthropic Built Scion, A Custom Source Control System, To Handle 30,000+ Daily Code Merges](https://anthropic.com/engineering/redesigning-source-control) — Anthropic moved its monorepo off git to Scion in five months because always-online agents pushed merges past 30,000 a day; the server owns history and merges, clients fetch only needed paths, and content-addressed caching cut CPU and memory needs about 200x versus its git mirrors.
- [Deno Joins Cloudflare](https://blog.cloudflare.com/deno-joins-cloudflare) — The Deno team is joining Cloudflare to merge its celld work with the open-source workerd runtime so that self-hosting Workers and Durable Objects becomes a supported path.
- [Meta Introduces Muse Wonder Frontier Model](https://research.meta.ai/blog/muse-wonder) — Meta launched Muse Wonder and Muse Wonder Full for agent tasks, built around Active Memory and Active Focus, available through its Model API and Muse Code.
- [TanStack Start 1.0 Is Stable](https://tanstack.com/blog/tanstack-start-1-0) — TanStack Start reaches a stable, API-committed 1.0 with per-route choice of SSR, data loading or client rendering, typed server functions and composable full-stack middleware.
- [OpenAI expands GPT-Live prompt-to-voice API access](https://developers.openai.com/api/docs/changelog) — The API changelog notes that since October 16 any API customer can create a custom voice from a text description for GPT-Live sessions, free to create and billed at normal session rates.
- [Gemini 4 Argon Now Available for Developers](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-4-argon/) — Google opened Gemini 4 Argon, its frontier model for complex software engineering and long-running tasks, on the paid Gemini API tier in AI Studio and Android Studio.

## Packages and tools

- [Cloudflare D1](https://developers.cloudflare.com/d1/) — Serverless SQLite database built for millions of small databases. · area: databases-orms
- [Durable Objects](https://developers.cloudflare.com/durable-objects/) — Stateful Cloudflare primitive that backs each D1 database with one SQLite instance. · area: devops-infra
- [Workers KV](https://developers.cloudflare.com/kv/) — Global key-value store caching D1's database-to-Durable-Object routing. · area: databases-orms
- [Hyperdrive](https://developers.cloudflare.com/hyperdrive/) — Connection pooling and caching for D1's central Postgres metadata queries. · area: databases-orms
- [ClickHouse](https://clickhouse.com) — Analytics database D1 uses to enforce row limits. · area: databases-orms
- [Firecracker](https://github.com/firecracker-microvm/firecracker) — MicroVM monitor behind DigitalOcean's agent sessions and Perplexity's SPACE. · area: devops-infra
- [Envoy](https://www.envoyproxy.io) — Proxy that enforces network policy and injects credentials for DigitalOcean's microVMs. · area: http-networking
- [PgBouncer](https://www.pgbouncer.org) — Postgres connection pooler in DigitalOcean's control plane. · area: databases-orms
- [Temporal](https://temporal.io) — Durable workflow engine used in DigitalOcean's MicroVM platform. · area: messaging-queues
- [@nudeui/icons](https://www.npmjs.com/package/@nudeui/icons) — Lea Verou's package implementing icons as CSS custom properties. · area: frontend-ui
- [ClangIR](https://llvm.github.io/clangir/) — MLIR-based intermediate representation now built into Clang by default. · area: build-tooling
- [Snowflake](https://www.snowflake.com) — Cloud data warehouse at the core of Booking.com's new data platform. · area: databases-orms
- [Apache Airflow](https://airflow.apache.org) — Workflow scheduler Booking.com wrapped so teams define DAGs in YAML. · area: devops-infra
- [pre-commit](https://pre-commit.com) — Git hook manager whose missing install Ned Batchelder's shell function warns about. · area: cli-terminal
- [TorchTitan](https://github.com/pytorch/torchtitan) — PyTorch's large-scale training platform, now with Zephon deterministic data loading. · area: ai-llm
- [SPACE](https://www.perplexity.ai/en-GB/hub/blog/open-sourcing-space) — Perplexity's open-sourced microVM sandbox platform for AI agents. · area: security
- [w64devkit](https://github.com/skeeto/w64devkit) — Portable Windows C toolchain that gets new tugz-based zip, unzip and gzip tools. · area: build-tooling
- [workerd](https://github.com/cloudflare/workerd) — Cloudflare's open-source Workers runtime that the Deno team will help make self-hostable. · area: runtime
- [Deno](https://deno.com) — JavaScript runtime whose team joined Cloudflare. · area: runtime
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack framework, now stable at 1.0. · area: web-frameworks
- [Gemini 4 Argon](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-4-argon/) — Google's frontier coding and long-task model, now on the paid Gemini API. · area: ai-llm

## Worth learning next

- Control-plane versus data-plane separation in multi-tenant system design
- Caching routing metadata with TTLs and heartbeat-based repair in a Node.js service

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/how-d1-manages-millions-of-databases
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a154ca02c964e61)
