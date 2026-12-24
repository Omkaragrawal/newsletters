---
title: "The AI Stack War: Closed Platforms vs. Open Infrastructure"
source: "Last Week in Plain English"
date: 2026-02-24
topic: llm-usage
tags: [claude-code, api-keys, terms-of-service, local-llm, release-notes, typescript]
link: "https://ipenewsletter.substack.com/p/the-ai-stack-war-closed-platforms"
gmail_thread: "19c8efc38f9ac244"
---

## Summary

Issue #242 argues the AI race is moving from model quality to control of boundaries. Anthropic changed its terms to forbid using consumer Claude Free/Pro/Max OAuth logins outside Claude's own apps, and Google reportedly suspended whole developer accounts for routing Gemini Ultra/Antigravity access through OpenCode. Meanwhile ggml.ai, the team behind llama.cpp, joined Hugging Face and stays open source. Tidbits cover a PayPal loan-app data leak, an AWS outage reportedly caused by an agent-made environment change, an AI backdoor-detection benchmark, and lobste.rs reverting a SQLite move; the releases section covers Tailwind 4.2, Hono 4.12, Prisma 7.4.1, TypeScript 6.0 Beta, pnpm 11 alpha and Claude Code 2.1.50.

## Key takeaways

- Products built on Claude must use metered API keys from the Claude Console; consumer subscription OAuth tokens can't power third-party apps, "Sign in with Claude", or proxies, which ends bring-your-own-subscription tools.
- Enforcement risk is bigger on platform accounts: a Google suspension can take Gmail, Photos, Android and Cloud projects with it, so keep experiments with grey-area tooling off your main identity.
- Whether this is wise depends on whether models are commodities (then model-agnostic harnesses win) or model plus harness improve together (then vertical integration, like Claude Code, wins).
- Agents are weak malware analysts for now: on stripped ~40MB binaries with Ghidra, even Opus 4.6 found injected backdoors only 49% of the time, with many false positives.
- TypeScript 6.0 Beta makes `strict` the default, defaults `module` to esnext and `target` to es2025, defaults `types` to an empty array, and deprecates ES5 output, `baseUrl`, classic resolution, AMD/UMD/SystemJS and `outFile` ahead of the Go-based TS 7.
- pnpm 11 alpha drops Node 18-21, turns on `strictDepBuilds` and `blockExoticSubdeps` by default, and moves workspace `.npmrc` settings into `pnpm-workspace.yaml`.

## Links

- [Anthropic: No, absolutely not, you may not use third-party harnesses with Claude subs](https://www.theregister.com/2026/02/20/anthropic_clarifies_ban_third_party_claude_access) — Coverage of Anthropic's terms change on consumer OAuth tokens in third-party tools. (not read: fetch limit)
- [ggml.ai joins Hugging Face](https://simonwillison.net/2026/Feb/20/ggmlai-joins-hugging-face/) — Notes on the llama.cpp team joining Hugging Face while the projects stay open source and community-governed. (not read: fetch limit)
- [We hid backdoors in ~40MB binaries and asked AI + Ghidra to find them](https://quesma.com/blog/introducing-binaryaudit/) — The BinaryAudit benchmark testing agents at finding backdoors in stripped executables. (not read: fetch limit)

The issue also links Google's AI forum reports of suspended accounts, PayPal's Working Capital data exposure, the Financial Times report on the AWS outage, a Bun CLI that turns API docs pages into a typed TypeScript client, and the lobste.rs MariaDB-to-SQLite rollback, and the open-source spotlight Arcmark (a macOS Arc-style bookmark sidebar for any browser); these were tracking links that couldn't be resolved.

## Packages and tools

- [hono](https://www.npmjs.com/package/hono) — Web framework; 4.12 makes TrieRouter about 1.5-2x faster, adds a `c.json()` fast path and a `$path()` client helper. · area: web-frameworks
- [prisma](https://www.npmjs.com/package/prisma) — ORM; 7.4.1 fixes a cursor pagination regression, interactive-transaction batching and JSONB deserialisation. · area: databases-orms
- [typescript](https://www.npmjs.com/package/typescript) — 6.0 Beta: strict by default, ES2025 target, Temporal and `Map.getOrInsert` types, `--stableTypeOrdering` for the move to 7.0. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — 11.0 alpha: MessagePack store index, pure ESM, stricter build defaults, `allowBuilds` map. · area: build-tooling
- [tailwindcss](https://www.npmjs.com/package/tailwindcss) — 4.2 adds logical-property utilities, four colour palettes and a webpack plugin; deprecates `start-*`/`end-*`. · area: frontend-ui
- [preact](https://www.npmjs.com/package/preact) — 10.28.4 fixes a crash when a sync effect unmounts the tree. · area: frontend-ui
- [jotai](https://www.npmjs.com/package/jotai) — 2.18 moves Babel preset to `jotai-babel` and fixes a reactivity bug. · area: frontend-ui
- [Spring Boot](https://github.com/spring-projects/spring-boot) — 4.1.0-M2 milestone with more OTLP config and RabbitMQ Streams service connections. · area: web-frameworks
- [Claude Code](https://www.anthropic.com/claude-code) — 2.1.50 adds worktree isolation in agent definitions, WorktreeCreate/WorktreeRemove hooks, `claude agents` command and many memory-leak fixes. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Local LLM inference engine whose team joined Hugging Face. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent caught up in the subscription-auth crackdown. · area: ai-llm

## Worth learning next

- TypeScript 6 migration checklist for a Node.js backend (strict, module/target defaults, `types` array).
- Running a local model with llama.cpp for offline or private workloads, and when it beats an API.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/the-ai-stack-war-closed-platforms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8efc38f9ac244)
