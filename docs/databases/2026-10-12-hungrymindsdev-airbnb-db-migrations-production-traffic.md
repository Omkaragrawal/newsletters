---
title: "Airbnb Tested DB Migrations With Real Production Traffic"
source: "Hungry Minds"
date: 2026-10-12
topic: databases
tags: [mysql, migrations, testing, postgres, digest]
link: "https://hungrymindsdev.substack.com/p/airbnb-tested-db-migrations-with"
gmail_thread: "1a130bf5593ae260"
---

## Summary

A weekly engineering digest whose lead story is Airbnb's system for capturing real MySQL traffic and replaying it against a test database before upgrades and capacity changes. Other items cover Postgres full-text search, Kubernetes' move to cgroup v2, MongoDB Atlas Infinite's disaggregated compute/storage, MCP cross-app access in TypeScript, Spanner Omni going GA outside Google Cloud, and a tip on using SKIP LOCKED for Postgres-backed job queues.

## Key takeaways

- Airbnb captures queries at the ProxySQL layer, giving one capture point across Java, Python and Ruby services without touching each app; a sidecar ships logs to object storage before proxy disks fill.
- A log processor rebuilds transactions per cluster in five-minute buckets; inserts are rewritten to keep production auto-increment IDs, and unordered result sets are handled when comparing outputs.
- Distributed replay workers with scheduled start times and speed factors reproduce concurrency and push capacity tests (e.g. +80% writes moved commit latency from ~6 ms to ~34 ms).
- A MySQL 5.7 to 8.0 replay found a query going from 0.03 s to 2.6 s, a regression synthetic benchmarks missed; captured data is encrypted and access-restricted.
- Postgres job queues: `SELECT ... FOR UPDATE SKIP LOCKED` lets multiple workers each claim a different row without a separate broker.
- Kubernetes put cgroup v1 into maintenance mode in v1.31; v2 (stable since v1.25) gives a unified hierarchy and better resource isolation.
- From Kubernetes v1.35, kubeadm's preflight check fails on cgroup v1 nodes unless `failCgroupV1: false` is set in the kubelet config, so move nodes to cgroup v2 before upgrading.

## Links

### Lead case study

- [Beyond synthetic testing: Capturing and replaying real database workloads at Airbnb](https://airbnb.tech/infrastructure/beyond-synthetic-testing-capturing-and-replaying-real-database-workloads-at-airbnb) — Airbnb replaced fragmented per-language query logging with capture at the ProxySQL layer, turns the logs into per-cluster replay datasets, and replays them against target MySQL databases for load tests, capacity planning and upgrade checks such as 5.7 to 8.0, where sysbench-style synthetic tests fell short.

### Software engineering articles

- [A Hitchhiker's Guide to Postgres Text Search](https://builders.cortex.io/blog/a-hitchhikers-guide-to-postgres-text-search) — Cortex swapped an in-memory, cron-built Lucene index for Postgres full-text search with weighted `tsvector` columns, GIN indexes, a custom query parser and Debezium plus Kafka CDC, getting 2x to 8.6x faster p95, about 40% less memory and index freshness of seconds.
- [What is Codemode](https://lucumr.pocoo.org/2026/10/6/codemode) — Armin Ronacher explains codemode, where an agent calls tools from a sandboxed JavaScript runtime on the harness side so it can loop, chain and keep intermediate results out of the model's context, and argues it complements bash rather than replacing it, though MCP needs better structured output for it.
- [The Shift to cgroup v2 in Kubernetes: What You Need to Know](https://kubernetes.io/blog/2026/10/06/kubernetes-cgroups-v2-shift) — The Kubernetes blog explains why cgroup v2 (stable since v1.25) replaces v1 (maintenance mode since v1.31) and says to move every Linux node to v2 before v1.35, where kubeadm's preflight check fails on v1 nodes unless `failCgroupV1: false` is set.
- [Atlas Infinite: MongoDB's Disaggregated Architecture](https://muratbuffalo.blogspot.com/2026/10/atlas-infinite-mongodbs-disaggregated.html) — Murat Demirbas describes MongoDB's new design with a Rust shared-storage layer (a log service, a page service and object storage), two logs (the logical oplog and a physical page-change log at WiredTiger checkpoints) and encryption on the compute node so storage never sees plaintext.
- [Build a Secure TypeScript MCP Client with Cross App Access (XAA)](https://developer.okta.com/blog/2026/10/09/typescript-mcp-sdk-cross-app-access) — Okta's tutorial builds a TypeScript MCP client that signs users in through the corporate IdP, exchanges that identity for an ID-JAG and then an access token, and calls a protected MCP server without per-app consent screens or shared service accounts.

### More articles

- [OpenAI shares progress in mathematical research](https://openai.com/index/sharing-ai-progress-in-mathematics) — OpenAI publishes results on open maths problems from an internal model in a GitHub repo, with Lean formalisations of many proofs, reasoning summaries, compute estimates and attempt statistics.
- [Reflection introduces Beam, a 501B-parameter open-weight model](https://reflection.ai/blog/introducing-beam) — Reflection AI's first open-weight model is a sparse mixture-of-experts with 501B total and 23B active parameters for coding and agent work, with Apache 2.0 weights promised later in the month.
- [Why don't more developers "use the platform"?](https://nolanlawson.com/2026/10/03/why-dont-more-developers-use-the-platform) — Nolan Lawson explains why developers choose npm libraries over built-in browser features and asks whether AI coding will push towards platform APIs or towards more redundant code.
- [The Agent Said It Was Done. The Database Disagreed](https://huggingface.co/blog/microsoft/thinkingbox) — Microsoft and Hugging Face's ThinkingBox grades agents on the database state they leave across 507 workflows run 20 times each, showing that single-run success hides poor repeat reliability.
- [Anti-Patterns in Software Blogging](https://refactoringenglish.com/blog/anti-patterns-software-blogging) — Michael Lynch lists common beginner blogging mistakes, from slow intros and assumed knowledge to bad mobile formatting, and how to fix them.
- [Ephemeral testing](https://lemire.me/blog/2026/10/05/ephemeral-testing) — Daniel Lemire suggests testing a component by having an AI agent build throwaway apps on it; where those builds struggle, the component likely has hidden state or poor docs.
- [When code is cheap, judgement becomes the job](https://swizec.com/blog/when-code-is-cheap-judgement-becomes-the-job) — Swizec Teller argues that with agents writing code, the real work is owning what ships, reviewing output and keeping architecture coherent, helped by encoded rules such as Markdown guidance and custom linters.
- [We built our own cloud agents runtime. Here's what we learned](https://posthog.com/blog/cloud-agents-runtime) — PostHog runs agent tasks from several products in sandboxed VMs using Temporal for durable runs and Modal for machines, and learned to survive sandbox death, accept follow-ups mid-run and enforce network blocks at the machine level.
- [calc-input, a custom input element that accepts mathematical formulas](https://bram.us/2026/10/08/calc-input-a-custom-input-element-that-accepts-mathematical-formulas) — Bramus's custom element shows a formula while editing and the result on blur, keeping native form submission and using a safe parser instead of `eval()`.
- [Railway-oriented programming](https://kciter.so/posts/railway-oriented-programming/en) — Explains handling errors as separate success and failure tracks with a Result type, building up from LBYL, EAFP, try-catch and monads, and covering recovery tracks and typed errors.

### Tech and AI trends

- [OpenAI launches Decisions API beta](https://developers.openai.com/api/docs/guides/decisions) — A faster API than Responses for evaluating text, images or JSON against your questions, returning typed answers: a probability (predicate), one of your options (choice) or a weighted score.
- [Claude Dashboards and Motion enter beta](https://claude.com/resources/articles/dashboards-and-motion) — Anthropic put Dashboards (live dashboards over company data) and Motion (animated explainers) into beta, and moved Docs, Slides and Design out of beta for all plans.
- [Chrome 155 adds JPEG XL decoding](https://developer.chrome.com/blog/jpeg-xl-in-chrome) — Chrome 155 decodes `.jxl` images using jxl-rs, a pure-Rust decoder with a Highway-style SIMD layer that keeps unsafe code to a few audited spots.
- [Mistral introduces Large 4](https://mistral.ai/news/mistral-large-4) — Mistral opened a public preview API for Large 4, a natively multimodal 1-trillion-parameter model with 52B active parameters, and plans to release open weights by month end.
- [Spanner Omni is generally available](https://cloud.google.com/blog/products/databases/spanner-omni-deploy-anywhere-version-of-spanner-is-now-ga/) — Self-managed Spanner is GA for on-prem, other clouds or local use, with SQL, graph, key-value, full-text and vector search in one engine, MCP Toolbox support, no availability SLA, and a free developer edition.
- [GitHub rewrites Copilot runtime in Rust](https://github.blog/ai-and-ml/generative-ai/migrating-the-github-copilot-runtime-to-rust-using-copilot/) — GitHub ported the Copilot agent runtime from TypeScript on Node.js to about 800,000 lines of Rust over roughly 14 weeks in 128 incremental PRs, with agents writing and cross-checking most code and humans owning architecture and merges.
- [Shopify moves Checkout Blocks to Polaris Web Components](https://shopify.engineering/upgrading-checkout-blocks-app-to-polaris-web-components) — Shopify moved five Checkout Blocks extensions from legacy React and Remote UI to remote-dom with Preact and Polaris web components to fit a 64KB limit, cutting bundles by 40% to 85% and load time by about 8% at p50.

## Packages and tools

- [ProxySQL](https://proxysql.com) — MySQL proxy where Airbnb captures production queries for replay. · area: databases-orms
- [MySQL](https://www.mysql.com) — Database whose 5.7 to 8.0 upgrade Airbnb validated with replayed traffic. · area: databases-orms
- [sysbench](https://github.com/akopytov/sysbench) — Synthetic benchmark tool that Airbnb found insufficient on its own. · area: testing
- [PostgreSQL](https://www.postgresql.org) — Full-text search with `tsvector` and GIN indexes, and `SKIP LOCKED` job queues in the coding tip. · area: databases-orms
- [Apache Lucene](https://lucene.apache.org) — Search library Cortex replaced with Postgres. · area: databases-orms
- [Debezium](https://debezium.io) — Change data capture platform feeding Cortex's search index updates. · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org) — Carries CDC events for Cortex's index and appeared in Airbnb's legacy capture. · area: messaging-queues
- [Kubernetes](https://kubernetes.io) — Now expects cgroup v2 nodes; kubeadm preflight errors on cgroup v1 from v1.35. · area: devops-infra
- [MongoDB Atlas](https://www.mongodb.com/atlas) — Managed MongoDB; Atlas Infinite separates compute from a Rust shared-storage layer. · area: databases-orms
- [@modelcontextprotocol/sdk](https://www.npmjs.com/package/@modelcontextprotocol/sdk) — TypeScript MCP SDK used in Okta's Cross App Access tutorial. · area: ai-llm
- [Temporal](https://temporal.io) — Durable workflow engine behind PostHog's cloud agent runs. · area: messaging-queues
- [Modal](https://modal.com) — Serverless compute platform providing PostHog's agent sandboxes. · area: devops-infra
- [Beam](https://reflection.ai/blog/introducing-beam) — Reflection AI's 501B-parameter open-weight MoE model. · area: ai-llm
- [Mistral Large 4](https://mistral.ai/news/mistral-large-4) — Mistral's 1T-parameter multimodal MoE model in public preview. · area: ai-llm
- [OpenAI Decisions API](https://developers.openai.com/api/docs/guides/decisions) — Beta API returning typed classifications, choices and scores. · area: ai-llm
- [jxl-rs](https://github.com/libjxl/jxl-rs) — Pure-Rust JPEG XL decoder now used by Chrome 155. · area: frontend-ui
- [Spanner Omni](https://cloud.google.com/blog/products/databases/spanner-omni-deploy-anywhere-version-of-spanner-is-now-ga/) — Self-managed Spanner, now generally available outside Google Cloud. · area: databases-orms
- [MCP Toolbox](https://github.com/googleapis/mcp-toolbox) — Google's MCP server toolkit for databases, supported by Spanner Omni. · area: ai-llm
- [preact](https://www.npmjs.com/package/preact) — Small React-compatible UI library used in Shopify's rebuilt checkout extensions. · area: frontend-ui
- [@remote-dom/core](https://www.npmjs.com/package/@remote-dom/core) — Shopify's library for rendering UI from a sandbox, replacing Remote UI. · area: frontend-ui

## Worth learning next

- Shadow traffic / traffic replay for testing database and service upgrades.
- Building a Postgres-backed job queue in Node.js with SKIP LOCKED vs using BullMQ or SQS.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/airbnb-tested-db-migrations-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a130bf5593ae260)
