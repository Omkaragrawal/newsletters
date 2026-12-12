---
title: "Shopify runs 1,700 mobile tests in 4 minutes"
source: "Hungry Minds"
date: 2026-11-09
topic: devops-observability
tags: [testing, ci-cd, coding-agents, postgres, digest]
link: "https://hungrymindsdev.substack.com/p/shopify-runs-1700-mobile-tests-in"
gmail_thread: "1a1c12648ed0c924"
---

## Summary
This weekly digest leads with Shopify's Reflex architecture: native Swift and Kotlin apps share a UI-free core whose ViewModels take actions and expose state as JSON, so one behavior test suite runs against both platforms without simulators. Shopify reports more than 1,700 such tests running in about four minutes in CI, giving humans and coding agents a fast feedback loop. Shorter items cover Cloudflare's targeted DNS rebuilds, Wise's automatic payment-vendor switching, OpenAI's Git backend, fencing a possibly-alive Postgres primary, and a TypeScript tip on fixtures that fail loudly.

## Key takeaways
- Separating app logic from presentation and exposing a small action/state contract makes behavior testable without rendering UI.
- Sharing tests (not implementation) across two platforms catches drift between them; fixtures replace only network and device boundaries.
- This gray-box layer checks state, not pixels, so it complements rather than replaces UI tests.
- Making behavior observable through a CLI or contract is what lets coding agents verify their own changes quickly.
- Cloudflare cut DNS build delay in half and memory by 85% by planning targeted rebuilds and batching updates per zone.
- Test fixtures that should always be valid should throw immediately on bad setup instead of passing undefined into tests.
- From the further reading: Booking.com cut compute cost of its largest Node.js service by 38% by swapping pm2 for wattpm worker threads, nginx balancing and GC tuning, with no code rewrite.

## Links

### Software engineering articles

- [Reflex: an architecture for building mobile apps with agents](https://shopify.engineering/reflex) — Shopify's MVVM-style mobile architecture keeps all app logic in a UI-free core, with each screen's ViewModel exposing state and actions through a strict contract and an introspection kit. A CLI drives that core headlessly, so one gray-box behavior suite keeps the Swift and Kotlin apps in sync without emulators.
- [Test and verification technique effectiveness with GPT-6 Astra](https://danluu.com/astra-testing/) — Dan Luu repeats his experiments on how well coding agents use testing techniques such as fuzzing and property-based testing, now with a newer model that reaches very high correctness more cheaply. He notes that results vary by task and are hard to generalise when benchmarks saturate.
- [How we halved DNS build delay and cut memory use by 85%](https://blog.cloudflare.com/dns-targeted-zone-builds) — Cloudflare replaced whole-zone DNS rebuilds on setting changes with a planner that picks the smallest safe build and a scheduler that merges updates per zone. Full builds fell by 40%, peak memory by 85% and build delay by half.
- [From Onboarding to Production: How I Built Dynamic Vendor Switching at Wise](https://medium.com/wise-engineering/from-onboarding-to-production-how-i-built-dynamic-vendor-switching-at-wise-876942d6031f) — A new Wise engineer describes automatic payment-vendor failover driven by two signals, declared vendor status and live conversion rate, with a per-request health classification. It ran in shadow mode first to prove the decisions before taking real traffic.
- [The hidden latency inside your database](https://planetscale.com/blog/the-hidden-latency-inside-your-database) — PlanetScale explains how network-attached volumes like EBS add a network hop to every disk operation and cap IOPS, and argues local NVMe is faster for cache-miss-heavy workloads, at the cost of handling durability and failover yourself (this is also a pitch for its Metal product).
- [Scaling Git at OpenAI](https://openai.com/index/scaling-git-at-openai/) — OpenAI built Pando, a Git-compatible backend for its monorepo that allows parallel writes to different branches with causal consistency and reuses packfiles for faster fetches. It reports roughly five times lower push latency while serving close to a petabyte of Git traffic a day.
- [Microservices can work for low-latency workloads, if you design for it](https://bencane.com/posts/2026-11-04-microservices-for-low-latency-workloads/) — Benjamin Cane lists the design choices that keep microservice calls fast: keep services in the same zone, reuse persistent connections, use HTTP/2 multiplexing, and watch how connection reuse skews load across instances.

### More articles

- [Pseudo-pseudo-classes for maximum interactive demos!](https://daverupert.com/2026/11/pseudo-pseudo-classes) — Dave Rupert shows how to display hover, active and focus states side by side in Storybook by rewriting a web component's stylesheet so `:hover` becomes a custom `:state(hover)` set through `ElementInternals`.
- [Node.js at scale, rebalanced: how we cut cost by 38%](https://medium.com/booking-com-development/node-js-at-scale-rebalanced-how-we-cut-cost-by-38-62ce247a3002) — Booking.com cut compute cost for its largest Node.js rendering service by 38% (30% fewer pods, 20% less memory per pod) without new hardware, by moving from pm2 to wattpm worker threads, balancing with nginx, tuning garbage collection and changing how modules reload.
- [The AI Cost of JavaScript Frameworks](https://nolanlawson.com/2026/10/28/the-ai-cost-of-javascript-frameworks/) — Nolan Lawson had AI agents build the same app in many frameworks and measured cost, quality and code size. Hono with htmx and Astro were cheapest and smallest, SvelteKit, Lit and Angular were costlier, and multi-page apps generally scored better than SPAs.
- [The MustCreate Pattern for Go Tests](https://mtlynch.io/notes/go-must-create-pattern/) — Michael Lynch uses Go generics to write one `MustCreate` helper that unwraps a constructor's value or fails the test immediately, replacing a pile of per-type helpers in test setup.
- [Resisting Cognitive Surrender](https://knlb.dev/essays/surrender) — An essay on the pull to accept agent output without understanding it, and how that leads to bad decisions, technical debt and losing touch with your own system. It suggests deliberate oversight and design that keeps code understandable.
- [We can do better than line-buffered output](https://nullprogram.com/blog/2026/11/05/) — Chris Wellons shows that line buffering slows non-interactive programs (unzip is the example) and proposes deadline-based flushing that keeps terminal output prompt while running near fully buffered speed.
- [How we continuously validate formal specifications in production](https://www.datadoghq.com/blog/engineering/continuous-formal-spec-validation/) — Datadog built FETCh, which checks real production behaviour against TLA+ specifications on an ongoing basis, and found a subtle bug that normal testing had missed.
- [Fencing a Postgres primary that might still be alive](https://clickhouse.com/blog/fencing-a-postgres-primary-that-might-still-be-alive) — Promoting a standby does not stop the old primary from accepting writes during a partition. ClickHouse's managed Postgres control plane layers fencing methods (stopping Postgres, changing `pg_hba.conf`, cloud-level isolation on AWS and GCP) and fails open so availability wins if all of them fail.
- [Change Data Capture in SQLite, Without the Triggers](https://turso.tech/blog/change-data-capture-in-sqlite-without-the-triggers) — Turso Database records row-level inserts, updates and deletes once a PRAGMA is set, grouping changes by transaction and capturing schema changes. The post covers building a restart-safe consumer and pruning the change log.

### Tech and AI trends

- [Meet *sshole, the vulnerability that lets hackers SSH into Linux devices](https://arstechnica.com/security/2026/11/vulnerability-allows-attackers-to-log-into-some-linux-devices-sans-password/) — Ars Technica reports an OpenSSH plus musl interaction, mainly on Alpine Linux without PAM, that lets attackers log into passwordless system accounts over SSH. Embedded devices are a concern and patching is advised.
- [OpenAI releases GPT-6 Cyber](https://openai.com/business/solutions/cybersecurity/) — The linked OpenAI page covers its security offering for defenders, the Daybreak program and partner network, rather than a model announcement; the newsletter describes it as a security-focused model release.
- [Kimi K3.1 Pro weights go public](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) — The Hugging Face card for Moonshot AI's open-weight multimodal mixture-of-experts model, with a 1 million token context window, benchmarks and deployment notes.
- [Anthropic uses Claude to investigate a protein structure](https://www.anthropic.com/research/investigating-vault-particles-with-claude) — Anthropic's biology lab reports the first 3D structure of a vault particle found in prokaryotes, built from 96 copies of one phage protein. Claude helped with database searches, protein engineering, a much faster isolation protocol and structural analysis.
- [METR assesses AI's role in Anthropic's research pace](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) — METR's high-access review estimates that capability progress at Anthropic is running at roughly twice the historical rate, with heavy AI use in R&D a likely factor, while stressing uncertainty and redacted evidence.
- [Blue Origin plans a new engine for New Glenn](https://arstechnica.com/space/2026/11/blue-origin-announces-rocket-upgrades-aimed-at-lower-costs-more-performance/) — Ars Technica covers the Northstar engine, meant to outperform the BE-4 at much lower manufacturing cost, and the GS3 third stage targeted for 2028.

## Packages and tools

- [Pando](https://openai.com/index/scaling-git-at-openai/) — OpenAI's Git-compatible storage backend for very large monorepos with parallel branch writes. · area: devops-infra
- [wattpm](https://www.npmjs.com/package/wattpm) — Platformatic Watt process manager that runs Node.js apps in worker threads; Booking.com replaced pm2 with it. · area: runtime
- [pm2](https://www.npmjs.com/package/pm2) — Node.js process manager that Booking.com moved away from. · area: runtime
- [nginx](https://nginx.org/) — Reverse proxy used by Booking.com to balance requests across Node.js workers. · area: http-networking
- [hono](https://www.npmjs.com/package/hono) — Small multi-runtime web framework; paired with htmx it was the cheapest stack in Nolan Lawson's agent benchmark. · area: web-frameworks
- [htmx](https://www.npmjs.com/package/htmx.org) — HTML-attribute library for server-driven interactivity, part of the cheapest benchmark stack. · area: frontend-ui
- [astro](https://www.npmjs.com/package/astro) — Content-focused multi-page web framework that scored low cost in the benchmark. · area: web-frameworks
- [Storybook](https://www.npmjs.com/package/storybook) — UI component workshop; the pseudo-pseudo-classes trick targets showing all states in it. · area: frontend-ui
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html) — Formal specification language; Datadog's FETCh validates production behaviour against TLA+ specs. · area: testing
- [Turso Database](https://turso.tech/) — SQLite-compatible database that now offers trigger-free change data capture via a PRAGMA. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Subject of the fencing article and the failover discussion. · area: databases-orms
- [OpenSSH](https://www.openssh.com/) — SSH server affected, together with musl, by the *sshole passwordless login flaw. · area: security
- [musl](https://musl.libc.org/) — C library used by Alpine Linux whose interaction with OpenSSH caused the flaw. · area: security
- [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) — Moonshot AI's open-weight multimodal model with a 1M token context. · area: ai-llm
- [PlanetScale Metal](https://planetscale.com/blog/the-hidden-latency-inside-your-database) — PlanetScale's database offering on local NVMe storage instead of network-attached volumes. · area: databases-orms

## Worth learning next
- Apply the same idea to a Node.js backend: expose service behavior through a thin action/state interface and run fast contract tests in CI.
- Read up on fencing in database failover (STONITH, fencing tokens) to avoid split-brain with Postgres replicas.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/shopify-runs-1700-mobile-tests-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c12648ed0c924)
