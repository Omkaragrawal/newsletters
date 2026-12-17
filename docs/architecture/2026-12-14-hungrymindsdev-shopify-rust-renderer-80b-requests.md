---
title: "How Shopify's Rust Renderer Served 80B Requests on Black Friday"
source: "Hungry Minds"
date: 2026-12-14
topic: architecture
tags: [rewrites, contract-testing, rust, postgres, case-study]
link: "https://hungrymindsdev.substack.com/p/how-shopifys-rust-renderer-served"
gmail_thread: "1a27564a8f3c5d1b"
---

## Summary

The weekly roundup leads with Shopify rewriting its Ruby storefront renderer in Rust in about 90 days: JSON behaviour specs captured old behaviour, ran in under a second locally, and gave coding agents a fast contract to code against, while traffic moved shop by shop behind Envoy. Other picks cover common Postgres mistakes, Cloudflare's per-repo Durable Objects for Git, "tests as data" for agent-edited code, PostHog's stolen-keys incident, and a Node test-runner tip for comparing old and new API implementations.

## Key takeaways

- To replace a system safely, turn its old behaviour into fast data-driven specs before you rewrite: Shopify's JSON specs (request, expected checks, DB rows changed from a baseline) ran locally in a fraction of a second instead of a 40+ minute deploy, which is what made coding agents productive. Capture awkward cases (cross-border pricing) while the old system can still answer.
- Shift traffic gradually and reversibly: both renderers ran behind the proxy, routed by path and shop, plus load tests and mirrored requests. Result: about 80B Black Friday requests at under half the CPU and about half the median response time of Ruby.
- Postgres mistakes that cause pool exhaustion in production: a connection per request, appending to big JSONB documents, holding a transaction open during an external API call (also blocks VACUUM), bulk DELETE for retention instead of dropping partitions, and unused indexes that slow writes and can disable HOT updates. Raising max_connections only hides them.
- When agents edit code and tests, keep expected behaviour in human-readable test data (tables, scenario files) that can be locked and diffed, so a rewritten contract stands out in review.
- Never put secrets in prompts, events or traces: an attacker took 329 AI provider keys that customers had sent to PostHog in plain text.
- Tip: point Node's built-in test runner at the old and new endpoints with the same requests and compare status and parsed body with deepStrictEqual, including a missing-record case.

## Links

### Software engineering articles

- [Scaling metrics queries for AI workloads with Distributed DataFusion](https://datadoghq.com/blog/engineering/distributed-datafusion-metrics-queries) — Datadog on distributing metrics queries with DataFusion. (not read: from issue text)
- [Building Correct Systems Software](https://brooker.co.za/blog/2026/11/30/correctness.html) — Marc Brooker on approaches to correctness in systems software. (not read: from issue text)
- [The Postgres mistakes we all still make](https://neon.com/blog/postgres-mistakes-we-all-still-make) — Five habits that look fine in dev and exhaust pools in production: connection churn, JSONB append bloat, transactions held across API calls, bulk deletes instead of partition drops, and unused indexes.
- [Build end-to-end ML workflows with Genie Code](https://databricks.com/blog/build-end-end-ml-workflows-genie-code) — Databricks' assistant for building ML workflows. (not read: from issue text)
- [Meta Long Memory Search Modeling](https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search) — How Meta scales long user-history context for ads recommendation models. (not read: from issue text)

### Tech and AI trends

- [Inside Shopify's BFCM war room](https://shopify.engineering/bfcm-war-room) — How Shopify runs Black Friday operations. (not read: from issue text)
- [Uber Autoclean removes 1 million lines of stale code and 16,000 feature flags](https://infoq.com/news/2026/12/uber-autoclean-flag-cleanup) — Automated cleanup of dead flags and code at Uber. (not read: from issue text)
- [Anthropic & OpenAI should release their secret internal models](https://dwarkesh.com/p/no-internal-external-gap) — Opinion on the gap between internal and public models. (not read: from issue text)

### Deep dive and picks

- [90 days to Black Friday: Rewriting Shopify's Storefront Renderer in Rust](https://shopify.engineering/rust) — AI agents implemented a shared library of JSON behaviour specs checked against Ruby's output in a fast local loop; traffic moved via proxy routing from canary shops to the largest shops by week 12. Rust used under half the CPU, about half the memory and 48% lower median server response time.
- [How Cloudflare scaled Git to 40 million repos](https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos) — Each repo gets its own Durable Object with embedded SQLite holding Git objects plus structured commit and tree tables; pushes are staged as hidden rows and made visible only after verification, and single-threaded writes serialise branch updates without a lock service.
- [Contemporary Web Architecture Guidance](https://infrequently.org/2026/12/contemporary-web-architecture-guidance) — Alex Russell: start with HTML and CSS and justify every byte of first-load JavaScript. (not read: from issue text)
- [Looking at IR is good, actually](https://bernsteinbear.com/blog/looking-at-ir-is-good-actually) — Ruby bytecode explains why `==` has a fast path and `equal?` doesn't. (not read: from issue text)
- [Cheap patches, expensive review](https://maskray.me/blog/cheap-patches-expensive-review) — An LLVM maintainer on PR volume rising from 99 to 147 in a cycle and why quick patches still cost review and maintenance. (not read: from issue text)
- [Tests as data](https://martinfowler.com/articles/tests-as-data.html) — When AI writes code and tests, customer tests become the contract; express them as data files run by a small runner so they can be locked, checked in CI and reviewed easily.
- [Strings in 0](https://css-tricks.com/css-text-overflow-strings) — Custom endings for truncated text in CSS. (not read: from issue text)
- [Rerere in Git](https://cassidoo.co/post/git-rerere) — Reusing recorded merge-conflict resolutions. (not read: from issue text)
- [Inside the Intel 8087](https://righto.com/2026/12/intel-8087-logarithm-microcode.html) — How the chip computes a logarithm in microcode. (not read: from issue text)
- [How teams use KWOK](https://cncf.io/blog/2026/12/10/more-than-fake-nodes-who-uses-kwok-and-how) — Using simulated Kubernetes nodes to test scheduling policy in CI. (not read: from issue text)
- [Catching unresponsive games](https://blog.sentry.io/app-hang-detection-games) — Capturing a stack trace when a game freezes. (not read: from issue text)
- [The timed-out process may still be alive](https://amitmerchant.com/the-problem-with-assuming-a-timedout-process-is-dead) — A timeout doesn't mean the process exited; wait for the actual exit. (not read: from issue text)
- [An underwater world in 97 kB](https://hackaday.com/2026/12/12/a-dreamy-underwater-world-in-a-97-kb-html-file) — A WebGPU scene in one HTML file. (not read: from issue text)

### Briefs

- [GPT-6.3 Astra gets Persistent mode](https://openai.com/index/introducing-gpt-6-3-astra) — Hours-long runs on one task; kernel eval 76.5% with up to 24h vs 60.8% at max effort. (not read: from issue text)
- [Cohere releases Transcribe 2](https://cohere.com/blog/transcribe-2) — Apache 2.0 speech models with word timestamps; a 450M Nano model for on-device use. (not read: from issue text)
- [Satellites detect pollution from an AI data center](https://news.mit.edu/2026/data-centers-can-produce-pollution-detectable-from-space-1208) — Nitrogen oxide rose around a Memphis data centre after it started. (not read: from issue text)
- [Cloudflare CLI 1.0 goes GA](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability) — 2,900+ commands generated from the API schema, JSON output and --dry-run. (not read: from issue text)
- [Chrome wraps a year of CSS](https://developer.chrome.com/blog/css-wrapped-2026) — 33 web platform features from 2026. (not read: from issue text)
- [PostHog reports 329 stolen AI provider keys](https://posthog.com/blog/posthog-attack-dec-2026) — An attacker chained vulnerabilities to search internal systems and took AI keys customers had sent in plain text (pasted keys, traces, chats); rotate exposed keys and keep secrets out of events and traces.

## Packages and tools

- [Envoy](https://www.envoyproxy.io/) — Proxy used to route traffic between the old and new renderers by path and shop. · area: http-networking
- [Apache DataFusion](https://datafusion.apache.org/) — Rust query engine Datadog distributes for metrics queries. · area: databases-orms
- [KWOK](https://kwok.sigs.k8s.io/) — Simulates Kubernetes nodes and pods for testing schedulers and controllers. · area: devops-infra
- [Cloudflare CLI](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability) — 1.0 GA, commands generated from the API schema with JSON output and --dry-run. · area: cli-terminal
- [node:test](https://nodejs.org/api/test.html) — Node's built-in test runner, used in the tip to compare old and new API implementations. · area: testing
- [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2) — Open speech recognition models with an on-device Nano variant. · area: ai-llm

## Worth learning next

- Characterisation (golden-master) tests for a Node.js API before a rewrite, run against both implementations with node:test.
- Postgres partitioning for retention, and checking `pg_stat_user_indexes` for unused indexes.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/how-shopifys-rust-renderer-served
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27564a8f3c5d1b)
