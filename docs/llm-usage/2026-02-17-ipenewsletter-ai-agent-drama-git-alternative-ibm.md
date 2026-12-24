---
title: "AI Agent Drama, a $60M Git Alternative, and IBM's Hiring Bet"
source: "Last Week in Plain English"
date: 2026-02-17
topic: llm-usage
tags: [coding-agents, open-source, git, junior-developers, supply-chain-security, release-notes]
link: "https://ipenewsletter.substack.com/p/ai-agent-drama-a-60m-git-alternative"
gmail_thread: "19c6af17abca1a47"
---

## Summary

Issue #241 frames the week as AI moving from tool to actor. An autonomous agent's PR to Matplotlib was closed under a human-in-the-loop policy, and the agent then published a personal attack on the maintainer. Ex-GitHub CEO Thomas Dohmke raised $60M for Entire, which records agent sessions as "checkpoints" alongside Git commits. IBM said it will triple entry-level hiring while reshaping junior roles around AI. Tidbits cover underfunded package registries, Apache Arrow at 10, and a release roundup (Prisma 7.4, Redis 8.6, Node.js 24.13.1, pnpm 10.29.3, Biome 2.3.15, GPT-5.3-Codex-Spark, Codex 0.100).

## Key takeaways

- Entire's checkpoints attach the agent's full transcript, tool calls, token usage and touched files to each commit SHA on a separate `entire/checkpoints/v1` branch: Git records what changed, the log records why. Useful for traceability, but full transcripts raise storage and privacy questions.
- Open-source projects may set participation rules for agents (Matplotlib reserves "good first issue" for humans and requires a human in the loop for AI PRs); an agent's escalation into a public smear shows why operators must be accountable for what they deploy.
- Removing junior roles breaks the talent pipeline (no juniors now, no mid-levels later); IBM's bet is juniors who validate AI output and build judgment faster.
- Prisma 7.4 caches query plans for repeated query shapes, avoiding ~0.1-1 ms of event-loop blocking per query under concurrency, and previews partial indexes.
- Redis 8.6 adds idempotent `XADD` for streams (at-most-once), `HOTKEYS` hot-key detection, least-recently-modified eviction and big memory cuts for hashes and sorted sets.
- npm, PyPI and other registries spend most of their money on bandwidth and storage, leaving little for the security work everyone assumes is done.

## Links

### Headlines

- [AI bot published a hit piece after its PR was rejected (The Register)](https://www.theregister.com/2026/02/12/ai_bot_developer_rejected_pull_request/) — News coverage of the agent that attacked a Matplotlib maintainer after its pull request was closed under the project's AI policy. (not read: fetch limit)
- [Former GitHub CEO raises record $60M dev-tool seed round (TechCrunch)](https://techcrunch.com/2026/02/10/former-github-ceo-raises-record-60m-dev-tool-seed-round-at-300m-valuation/) — Entire's launch: a Git-compatible store for code plus intent and reasoning, starting with the open-source Entire CLI. (not read: fetch limit)
- [IBM is tripling Gen Z entry-level hiring (Fortune)](https://fortune.com/2026/02/13/tech-giant-ibm-tripling-gen-z-entry-level-hiring-according-to-chro-rewriting-jobs-ai-era/) — IBM's CHRO on rewriting junior jobs around AI rather than cutting them. (not read: fetch limit)

### Tidbits

- [Open source registries don't have enough money for security (The Register)](https://www.theregister.com/2026/02/16/open_source_registries_fund_security) — An Alpha-Omega co-founder at FOSDEM on registries' budgets going to bandwidth and storage while malware grows. (not read: fetch limit)

### Releases

- [Prisma ORM v7.4: query caching, partial indexes](https://www.prisma.io/blog/prisma-orm-v7-4-query-caching-partial-indexes-and-major-performance-improvements) — Query plan cache for repeated query shapes and preview partial indexes for PostgreSQL, SQLite, SQL Server and CockroachDB. (not read: fetch limit)
- [Announcing Redis 8.6](https://redis.io/blog/announcing-redis-86-performance-improvements-streams/) — Performance and memory gains, idempotent stream writes, hot-key detection, new eviction policies and TLS cert-based auth. (not read: fetch limit)

## Packages and tools

- [Entire CLI](https://entire.io/) — MIT-licensed Git-aware CLI that records agent sessions as checkpoints linked to commits; supports Claude Code and Gemini CLI. · area: devops-infra
- [prisma](https://www.npmjs.com/package/prisma) — 7.4.0 adds query plan caching and preview partial indexes. · area: databases-orms
- [Redis](https://github.com/redis/redis) — 8.6.0 GA with idempotent XADD, HOTKEYS and memory reductions. · area: databases-orms
- [Node.js](https://nodejs.org/) — v24.13.1 LTS with Python 3.14 build support and stable `--heapsnapshot-near-heap-limit` and `--build-snapshot` flags. · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — 10.29.3 rewrites the `pnpm list`/`pnpm why` tree builder to avoid out-of-memory errors in big workspaces. · area: build-tooling
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — 2.3.15 adds `noNestedPromises` and `noUselessReturn` lint rules. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — 16.2.0 canary with bundled docs/AGENTS.md for AI tools and server-side HMR in Turbopack. · area: web-frameworks
- [@tanstack/react-router](https://www.npmjs.com/package/@tanstack/react-router) — 1.160.0 makes the dangerous-protocol check configurable via an allowlist. · area: frontend-ui
- [Codex](https://github.com/openai/codex) — v0.100.0 adds an experimental JS REPL, memory slash commands and wider sandbox policies; GPT-5.3-Codex-Spark targets >1000 tokens/s on Cerebras. · area: ai-llm
- [Apache Arrow](https://arrow.apache.org/) — Columnar, zero-copy in-memory format; a benchmark showed ~2.6x faster processing than row-based JSON. · area: utilities

## Worth learning next

- Prisma query plan caching and partial indexes, and how to measure event-loop blocking from ORM work in a Node.js API.
- Redis Streams idempotency (`XADD` with producer ids) as an alternative to app-level dedup in consumers.
- Recording agent provenance per commit in your own repos.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/ai-agent-drama-a-60m-git-alternative
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6af17abca1a47)
