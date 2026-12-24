---
title: "Gemini, Cline & Claude Prove Our Security Model Is Broken"
source: "Last Week in Plain English"
date: 2026-03-10
topic: security
tags: [ai-security, prompt-injection, supply-chain-security, browser-security, github-actions, vulnerability-research]
link: "https://ipenewsletter.substack.com/p/gemini-cline-and-claude-prove-our"
gmail_thread: "19cd716e81e3723f"
---

## Summary

The issue argues that three stories in one week share a cause: an AI component was added to a system whose threat model never accounted for it. A Chrome flaw (CVE-2026-0628) let any basic extension inject code into the privileged Gemini side panel; Cline's AI issue-triage bot was prompt-injected through a GitHub issue title, leading to a poisoned Actions cache, stolen npm tokens and a backdoored `cline@2.3.0`; and Claude Opus 4.6 found 22 new Firefox vulnerabilities in two weeks, undercutting the idea that finding zero-days is hard. It closes with tidbits (DuckDB on a $500 laptop, GPT-5.4) and a release roundup for Astro, Next.js, SolidJS 2.0, Hono, tRPC, pnpm 11, Codex and Claude Code.

## Key takeaways

- Never feed untrusted public input (issue titles, PR bodies, comments) raw into an AI bot that has shell access or secrets; the Cline chain went prompt injection, arbitrary code execution, Actions cache poisoning (10 GB+ of junk to force LRU eviction), token theft, malicious publish.
- Keep low-privilege workflows (triage bots) from sharing caches with release workflows, isolate publish credentials, and verify revoked tokens are really revoked: Cline rotated the wrong one and the real one was used six days later.
- Existing controls missed it: `npm audit` saw nothing because the payload (OpenClaw) is not malware, and the package differed only by one `postinstall` line, so lock installs down (`--ignore-scripts`, provenance checks) and watch lifecycle scripts.
- A built-in AI assistant is a new privileged actor: the Gemini panel had camera, microphone, file and screenshot access, so any extension that could talk to it inherited those powers.
- AI now outpaces human review for bug finding: 22 Firefox vulnerabilities (14 high-severity, almost a fifth of 2025's high-severity fixes) from about 6,000 C++ files and 112 reports, while working exploits succeeded only 2 times in several hundred tries for about $4,000 of API credits.
- pnpm 11 alpha moves its store to SQLite (WAL for concurrent access), isolates global installs per package, publishes without the npm CLI and adds `pnpm sbom` (CycloneDX/SPDX); Hono 4.12.4 fixes injection and bypass bugs in `streamSSE()`, `setCookie()` and Serve Static, so upgrade now.

## Links

### The headlines

- [Gemini Live in Chrome hijacking (Unit 42)](https://unit42.paloaltonetworks.com/gemini-live-in-chrome-hijacking/) — Palo Alto's write-up of CVE-2026-0628: an extension with basic permissions could inject JavaScript into the Gemini Live panel, which runs with browser-level privileges, reaching camera, microphone, local files and site screenshots; reported in October 2025 and fixed in early January 2026.
- [How People Use ChatGPT (NBER)](https://www.nber.org/papers/w34255) — Study of 1.1 million ChatGPT conversations; the issue cites it for half of usage coming from 18 to 25 year olds, 73% non-work messages and coding at only 4.2%. (not read: fetch limit)
- [Cline supply chain attack: prompt injection to GitHub Actions (Snyk)](https://snyk.io/blog/cline-supply-chain-attack-prompt-injection-github-actions) — Reconstructs the chain from a malicious issue title to a poisoned shared Actions cache restored by the nightly release job, exposed publish tokens and the unauthorized `cline@2.3.0`; lessons are limiting agent execution, never prompting with raw untrusted input, separating caches across privilege levels and isolating publish credentials.
- [Cline post-mortem: unauthorized CLI npm publish](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm) — Cline's own incident write-up. (not read: fetch limit)
- [Anthropic and Mozilla: hardening Firefox with Claude](https://www.anthropic.com/news/mozilla-firefox-security) — Two weeks of Claude Opus 4.6 bug hunting found 22 vulnerabilities, 14 rated high-severity, fixed in Firefox 148.0; nearly 6,000 C++ files scanned and 112 reports filed, with exploitation working in only two of several hundred attempts.

### TidBits

- [The practical limits of DuckDB on commodity hardware](https://dev.to/prithwish_nath/the-practical-limits-of-duckdb-on-commodity-hardware-f76) — Benchmarks DuckDB on a roughly $500 laptop (i5, 16 GB RAM) up to 50 million rows: most queries stay interactive up to 5 to 10 million rows, window functions reach about 67 s at 50 million, and memory peaked near 1.2 GB with no spill to disk.

The issue also covers GPT-5.4 (reasoning, coding and native computer use in one model, with tool search cutting tokens 47% across large MCP setups), Proton Mail handing payment data to the FBI, Nvidia saying it will stop investing in OpenAI and Anthropic after their IPOs, and the White House "Ratepayer Protection Pledge" on datacenter power; those links were tracking redirects only.

### Open source spotlight

- [OxiMedia](https://github.com/cool-japan/oximedia) — Clean-room pure Rust rewrite of FFmpeg and OpenCV (codecs, containers, streaming, filter graphs, detection, tracking), async on Tokio, one binary, runs in WASM. (not read: fetch limit)

## Packages and tools

- [cline](https://www.npmjs.com/package/cline) — AI coding agent CLI; version 2.3.0 was a malicious publish that installed OpenClaw via `postinstall` for about 8 hours. · area: security
- [claude-code-action](https://github.com/anthropics/claude-code-action) — GitHub Action running Claude Code in workflows; misconfigured with raw issue titles in the prompt in the Cline incident. · area: devops-infra
- [astro](https://www.npmjs.com/package/astro) — v6.0.0-beta.20: security hardening for CSRF origin checks, cookie parsing, pathname normalization and an env-var leak via `vite.envPrefix`; adds body size limits. · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — v16.2.0-canary.83: depth-based URL validation, experimental cached navigations, better partial fallback routes. · area: web-frameworks
- [solid-js](https://www.npmjs.com/package/solid-js) — 2.0 beta: async-first signals and memos, `<Loading>`, `isPending()`, `action()` with optimistic stores, microtask-batched updates; breaking changes to `<For>`, `createEffect`, `onMount`. · area: frontend-ui
- [Elixir](https://github.com/elixir-lang/elixir) — v1.20.0-rc.2: about 10% faster compiles, optional interpreted module definitions, cross-clause type inference, fewer recompilations. · area: runtime
- [hono](https://www.npmjs.com/package/hono) — v4.12.4: security fixes for SSE, cookie and static serve middleware. · area: web-frameworks
- [@trpc/server](https://www.npmjs.com/package/@trpc/server) — v11.12.0: fixes SSE reconnection after `maxDurationMs` and a React Query `skipToken` type error. · area: http-networking
- [pnpm](https://www.npmjs.com/package/pnpm) — v11 alpha 13: SQLite store, isolated global installs, publish without npm CLI, reverse `pnpm why`, new `pnpm sbom`. · area: build-tooling
- [@openai/codex](https://www.npmjs.com/package/@openai/codex) — v0.112.0: `@plugin` mentions, model catalog updates, sandbox security fixes. · area: ai-llm
- [@anthropic-ai/claude-code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — v2.1.71: `/loop` command and cron-style scheduling of prompts within a session, stability fixes. · area: ai-llm
- [DuckDB](https://github.com/duckdb/duckdb) — In-process analytical database, benchmarked here on cheap hardware. · area: databases-orms
- [OxiMedia](https://github.com/cool-japan/oximedia) — Pure Rust media processing and computer vision framework. · area: utilities

## Worth learning next

- Review any GitHub Actions in your repos that run AI agents on public events: what secrets and caches they can reach, and whether untrusted text reaches the prompt.
- Add `npm ci --ignore-scripts` (or an allow-list) and provenance checks to CI for Node.js services.
- Upgrade Hono if you use its SSE or cookie helpers, and try `pnpm sbom` for a dependency inventory.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/gemini-cline-and-claude-prove-our
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd716e81e3723f)
