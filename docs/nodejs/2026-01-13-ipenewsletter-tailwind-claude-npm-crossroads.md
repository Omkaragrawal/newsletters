---
title: "Tailwind, Claude, and NPM at a Crossroads in the New AI Era"
source: "Last Week in Plain English"
date: 2026-01-13
topic: nodejs
tags: [open-source, npm, supply-chain, claude-code, ai-impact, digest]
link: "https://ipenewsletter.substack.com/p/tailwind-claude-and-npm-are-at-a"
gmail_thread: "19bb6b2cebd0652a"
---

## Summary

Issue #236 of In Plain English's weekly roundup covers three stories where AI shifted the economics or security of developer platforms: Tailwind Labs laying off most of its engineers as AI tools cut docs traffic and sales, Anthropic blocking third-party tools that spoof the Claude Code client to use flat-rate subscriptions, and npm's plan for staged publishing after the 2025 supply-chain attacks. It ends with tidbits (Effect-TS ingestion pipelines, ChatGPT Health, Meta's nuclear deals, Claude Cowork, Bose's SoundTouch API), an open-source spotlight and a release digest. The web version is for paid subscribers; the email carries the full text.

## Key takeaways

- Usage is not sustainability: Tailwind CSS has about 75 million monthly downloads and is the most-used CSS framework, yet revenue fell close to 80% and docs traffic about 40% because AI tools answer questions and write Tailwind code without users ever visiting the docs where paid products were sold.
- Anthropic now only sanctions heavy Claude use through the metered API or its own Claude Code client; tools that spoofed the Claude Code harness to run agent loops on Pro/Max subscriptions (such as OpenCode) are blocked for good. Workflows that depend on spoofed clients or personal subscriptions are a temporary exploit, not a platform.
- npm staged publishing will add an MFA-approved review window before a release goes live. The newsletter argues it won't stop attackers with valid credentials and adds approval fatigue; anomaly detection (new geolocations, odd hours, sudden publish velocity) would help more.
- npm trusted publishing (OIDC) still can't publish brand-new packages, needs manual per-package setup and supports few CI providers.
- Claude Code 2.1.4 patches a command-injection bug and a long-standing WASM memory leak, and now writes oversized tool output to temp files instead of truncating it.

## Links

### Headlines

- [Adam Wathan on Tailwind's layoffs (Simon Willison)](https://simonwillison.net/2026/jan/7/adam-wathan/) — Quotes Wathan: 75% of the engineering team laid off because revenue is down close to 80% while usage keeps growing, and docs traffic (the funnel to paid products) is down about 40% since early 2023.
- [Anthropic cracks down on unauthorized Claude usage by third-party harnesses (VentureBeat)](https://venturebeat.com/technology/anthropic-cracks-down-on-unauthorized-claude-usage-by-third-party-harnesses) — Anthropic confirmed safeguards that stop tools like OpenCode spoofing Claude Code to use Pro/Max subscriptions, and separately cut xAI's access through Cursor under terms that bar building competing models.
- [npm to implement staged publishing (Socket)](https://socket.dev/blog/npm-to-implement-staged-publishing) — npm will hold releases for MFA-verified owner approval before they go live, following the Shai-Hulud attacks and the disruptive migration away from classic tokens.

### Tidbits

- [Building a fault-tolerant web data ingestion pipeline with Effect-TS](https://javascript.plainenglish.io/building-a-fault-tolerant-web-data-ingestion-pipeline-with-effect-ts-0bc5494282ba) — Scrapes pages with Puppeteer through a proxy and parses with cheerio, using Effect's tagged errors, `tryPromise`, `acquireUseRelease` for browser cleanup, `Schedule` retries filtered by error type and a simple rate limit.
- [Introducing ChatGPT Health (OpenAI)](https://openai.com/index/introducing-chatgpt-health/) — A separate ChatGPT space that can connect medical records and wellness apps, with health chats and memories isolated, extra encryption and no use for training foundation models.
- [Meta's nuclear energy projects (Meta)](https://about.fb.com/news/2026/01/meta-nuclear-energy-projects-power-american-ai-leadership/) — Deals with Vistra, TerraPower and Oklo for up to 6.6 GW by 2035: about 2.1 GW from existing Vistra plants, up to 2.8 GW of TerraPower Natrium units and up to 1.2 GW from Oklo in Ohio.
- [Cowork: Claude Code for the rest of your work (Anthropic)](https://claude.com/blog/cowork-research-preview) — Cowork lets Claude carry out multi-step knowledge work (decks, spreadsheets, research reports) across chosen files and tools, steerable from web, desktop or mobile.
- [Bose publishes the SoundTouch API (It's FOSS)](https://itsfoss.com/news/bose-soundtouch-api/) — Bose pushed SoundTouch end of life to 6 May 2026 and released the full Web API docs under a revocable royalty-free licence (no source code), so owners can build their own control apps.

### Open source spotlight

- [AbleMouse](https://aradzhabov.github.io/gagarin_data_labs/able_mouse.html) — Open-source DIY assistive device on an ESP32 board that moves the cursor with tongue movements or pedals, under $10 in parts, working with Windows, macOS and Android.

### Releases

- [Elixir v1.20.0-rc.0: type inference of all constructs](https://elixir-lang.org/blog/2026/01/09/type-inference-of-all-and-next-15/) — The compiler now infers types from patterns, guards and function bodies across the whole language to flag likely errors without code changes; later RCs add cross-clause and cross-dependency inference.
- [Codex rust-v0.80.0](https://newreleases.io/project/github/openai/codex/release/rust-v0.80.0) — Adds thread forking in the protocol and app server, a requirements list endpoint, metrics counters, an elevated-sandbox onboarding flow and explicit skill invocation through the v2 API.
- [pnpm 10.28](https://pnpm.io/blog/releases/10.28) — `beforePacking` hook to edit `package.json` at publish time, the filtered-install slowdown fixed, and `requiredScripts` in `pnpm-workspace.yaml`.
- [react-hook-form releases](https://github.com/react-hook-form/react-hook-form/releases) — v7.71.0 memoises context values and splits out the control context for big nested forms, and fixes disabled-field behaviour. (not read: from issue text)

## Packages and tools

- [Tailwind CSS](https://www.npmjs.com/package/tailwindcss) — Utility-first CSS framework; maker cut most of its engineering team as AI dried up docs-driven sales. · area: frontend-ui
- [OpenCode](https://opencode.ai/) — Open-source terminal coding agent; its Claude subscription access via a spoofed Claude Code client was blocked. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent CLI; 2.1.4 fixes a command-injection bug and a WASM memory leak, and saves large outputs to temp files. · area: ai-llm
- [Codex CLI](https://github.com/openai/codex) — OpenAI's coding agent; 0.80.0 adds thread forking and explicit skill invocation. · area: ai-llm
- [effect](https://www.npmjs.com/package/effect) — TypeScript library for typed errors, retries, resource safety and composition. · area: utilities
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation used for scraping in the Effect pipeline. · area: testing
- [cheerio](https://www.npmjs.com/package/cheerio) — Server-side HTML parsing with a jQuery-like API. · area: utilities
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 10.28 adds `beforePacking`. · area: build-tooling
- [react-hook-form](https://www.npmjs.com/package/react-hook-form) — React forms library; 7.71.0 performance fixes. · area: frontend-ui
- [react-native](https://www.npmjs.com/package/react-native) — 0.84.0-rc.0 removes legacy-architecture modules and moves Animated to a native C++ backend; newsletter says wait before upgrading. · area: frontend-ui
- [@tanstack/react-router](https://www.npmjs.com/package/@tanstack/react-router) — Type-safe router; 1.149.0 adds regex for index and route tokens. · area: frontend-ui
- [Polars](https://github.com/pola-rs/polars) — DataFrame library; Python 1.37.0 speeds SQL ORDER BY, streams CSV/NDJSON sinks and drops Python 3.9. · area: databases-orms
- [Elixir](https://elixir-lang.org/) — 1.20 RC brings whole-program type inference. · area: runtime

## Worth learning next

- Set up npm trusted publishing (OIDC) for any package you maintain and check how staged publishing will fit into its release CI.
- Try Effect's typed errors and retry schedules in a Node.js ingestion job (for example a webhook or scraper worker) and compare with hand-written try/catch and retry code.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/tailwind-claude-and-npm-are-at-a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb6b2cebd0652a)
