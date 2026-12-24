---
title: "Google Makes Its Biggest Deal Ever, NVIDIA Bets on Neoclouds"
source: "Last Week in Plain English"
date: 2026-03-17
topic: cloud-aws
tags: [cloud, ai-infrastructure, temporal, supply-chain, ai-news, build-tools]
link: "https://ipenewsletter.substack.com/p/google-makes-its-biggest-deal-ever"
gmail_thread: "19cfb22b8e83ff2f"
---

## Summary

A weekly dev roundup framed around old assumptions being fixed: Alphabet closes its $32B purchase of multi-cloud security firm Wiz, Nvidia puts $2B into AI-only "neocloud" Nebius, and JavaScript's Temporal date/time API reaches Stage 4 for ECMAScript 2026. Tidbits cover a local dbt + DuckDB analytics pipeline, which domains LLMs cite most, the return of the Glassworm invisible-Unicode supply-chain attack, and Cloudflare's Cap'n Web RPC. The release notes rate upgrades for Nuxt 4.4, Polars 1.39, Node.js 25.8.1, Prisma 7.5, Vite 8 and Claude Code 2.1.73.

## Key takeaways

- Glassworm hides payloads in invisible Unicode characters inside empty-looking strings, decodes them at runtime and passes them to `eval()`; it now spreads across GitHub, npm and the VS Code marketplace with LLM-written cover commits (doc tweaks, version bumps) that pass review. Scan diffs for invisible characters and flag dynamic `eval`.
- Temporal replaces `Date` with immutable, purpose-built types: `Temporal.Instant` (exact time), `ZonedDateTime` (with time zone), `PlainDate` (date only) and `Duration`. Firefox and Chrome/Edge ship it, TypeScript 6 has types, Node.js support is pending.
- Wiz (a CNAPP covering AWS, Azure and GCP) cost about 45-50x revenue: Google is buying enterprise security credibility for AI workloads, after Mandiant in 2022.
- Nvidia's $2B for about 8.3% of Nebius (5+ GW of Nvidia infrastructure by 2030) shows its strategy: back GPU-only clouds as distribution rather than compete with hyperscalers.
- Prisma 7.5 adds nested transaction rollbacks via savepoints; Node.js 25.8.1 fixes extensionless CommonJS files inside `"type": "module"` packages; Vite 8 swaps esbuild + Rollup for Rust-based Rolldown (10-30x faster builds).

## Links

### Headlines

- [Google completes $32B acquisition of Wiz](https://techcrunch.com/2026/03/11/google-completes-32b-acquisition-of-wiz/) — Coverage of Alphabet closing its largest-ever deal for the cloud security platform Wiz. (not read: fetch limit)
- [NVIDIA and Nebius partner to scale full-stack AI cloud](https://nvidianews.nvidia.com/news/nvidia-and-nebius-partner-to-scale-full-stack-ai-cloud) — Nvidia's announcement of its $2B investment and partnership with Nebius, including early access to Rubin, Vera CPUs and BlueField storage. (not read: fetch limit)
- [Temporal: the 9-year journey to fix time in JavaScript](https://bloomberg.github.io/js-blog/post/temporal/) — Bloomberg's history of the Temporal proposal from 2017 to Stage 4. (not read: fetch limit)

### TidBits

- [Most-cited domains in LLM answers](https://higoodie.com/blog/most-cited-domains-llms/) — Study of 5.7 million AI citations in which Wikipedia and Reddit lead, followed by Reuters, YouTube and Forbes; GitHub (#18) and Stack Overflow (#26) are the only developer platforms in the top 30. (not read: fetch limit)
- [Glassworm returns: invisible Unicode attack on GitHub, npm and VS Code](https://www.aikido.dev/blog/glassworm-returns-unicode-attack-github-npm-vscode) — Aikido's write-up of the new Glassworm wave hiding eval'd payloads in invisible characters. (not read: fetch limit)
- [Cap'n Web: a new RPC system for browsers and web servers](https://blog.cloudflare.com/capnweb-javascript-rpc-library/) — Cloudflare's pure-TypeScript RPC library where remote calls look like local function calls, with no schemas, over WebSocket, HTTP or postMessage, under 10 KB and dependency-free. (not read: fetch limit)

### Open source spotlight

- [GitAgent](https://github.com/open-gitagent/gitagent) — MIT spec and CLI that turn a Git repo into a portable agent definition (`agent.yaml`, `SOUL.md`, rules, tools, memory, compliance policies) and export it to OpenAI, CrewAI or Claude Code. (not read: fetch limit)

### Releases

- [Nuxt 4.4](https://nuxt.com/blog/v4-4) — Custom `useFetch`/`useAsyncData` factories, Vue Router v5, a `useAnnouncer` accessibility composable and file routing on unrouting (up to 28x faster dev route updates). (not read: fetch limit)
- [Preact 10.29.0](https://github.com/preactjs/preact/releases/tag/10.29.0) — Adds `flushSync` for React compatibility and trims `preact/compat`. (not read: fetch limit)
- [Prisma 7.5.0](https://github.com/prisma/prisma/releases/tag/7.5.0) — Nested transaction rollbacks via savepoints, MySQL binary protocol and PG adapter typing fixes. (not read: fetch limit)
- [Vite 8.0](https://vite.dev/blog/announcing-vite8) — Rolldown replaces esbuild and Rollup, React plugin moves to Oxc, plus integrated devtools and tsconfig paths. (not read: fetch limit)
- [Introducing Nemotron 3 Super](https://developer.nvidia.com/blog/introducing-nemotron-3-super-an-open-hybrid-mamba-transformer-moe-for-agentic-reasoning/) — Open 120B-parameter (12B active) hybrid Mamba-Transformer MoE with a 1M-token context, released with weights, data and training recipes. (not read: fetch limit)

## Packages and tools

- [prisma](https://www.npmjs.com/package/prisma) — Node.js ORM; 7.5.0 adds nested transaction rollbacks via savepoints · area: databases-orms
- [vite](https://www.npmjs.com/package/vite) — Build tool; 8.0 is powered by the Rust bundler Rolldown · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — JS bundler; 0.27.4 fixes a CSS media query parsing regression · area: build-tooling
- [nuxt](https://www.npmjs.com/package/nuxt) — Full-stack Vue framework; 4.4 adds typed data-fetch factories and Vue Router v5 · area: web-frameworks
- [preact](https://www.npmjs.com/package/preact) — Small React alternative; 10.29.0 adds `flushSync` · area: frontend-ui
- [Node.js](https://github.com/nodejs/node) — v25.8.1 fixes extensionless CJS files in ESM-type packages plus crypto and build fixes · area: runtime
- [Polars](https://github.com/pola-rs/polars) — DataFrame library; Python 1.39.0 speeds up streaming, predicate pushdown and cloud CSV scans · area: utilities
- [capnweb](https://github.com/cloudflare/capnweb) — Cloudflare's JavaScript-native object-capability RPC over WebSocket, HTTP and postMessage · area: http-networking
- [GitAgent](https://github.com/open-gitagent/gitagent) — Git-native format and CLI for portable AI agent definitions · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent CLI; 2.1.73 fixes freezes and session corruption and adds `modelOverrides` for Bedrock/Vertex/Foundry · area: ai-llm
- [dbt](https://github.com/dbt-labs/dbt-core) — SQL transformation framework used in the local analytics pipeline tidbit · area: databases-orms
- [DuckDB](https://github.com/duckdb/duckdb) — In-process analytical database paired with dbt for a local pipeline · area: databases-orms

## Worth learning next

- Supply-chain defence for Node.js repos: detecting invisible Unicode, lockfile review and blocking `eval` in CI.
- Migrating Node.js date handling from Moment/date-fns to Temporal (and polyfills until Node ships it).
- Prisma savepoints for nested transactions in payment-style workflows.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/google-makes-its-biggest-deal-ever
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfb22b8e83ff2f)
