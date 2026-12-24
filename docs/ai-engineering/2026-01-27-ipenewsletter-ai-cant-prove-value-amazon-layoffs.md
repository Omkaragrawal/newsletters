---
title: "AI Still Can't Prove Value. Companies Are Firing 30k Anyway."
source: "Last Week in Plain English"
date: 2026-01-27
topic: ai-engineering
tags: [ai-news, ai-adoption, nodejs-releases, supply-chain-security, security-news]
link: "https://ipenewsletter.substack.com/p/ai-still-cant-prove-value-companies"
gmail_thread: "19bfecb5ddece4e2"
---

## Summary

Issue #238 argues that AI deployment is running ahead of any defined requirement. It covers three stories: Anthropic publishing Claude's constitution (and what that means for anyone building on the API), a PwC survey where 56% of CEOs saw no revenue or cost benefit from AI, and Amazon cutting about 30,000 corporate jobs while committing roughly $40B to AI datacenters. Tidbits cover a Kafka-based Google SERP monitor, TikTok's new US privacy policy, a 149M-credential infostealer leak, a team that deleted 70% of its flaky tests, and NVIDIA's alleged deal-making with Anna's Archive. The releases section rates Node.js 25.4.0, Fastify 5.7.2, Prisma 7.3.0, Playwright 1.58, pnpm 10.28.2 and Codex 0.90.

## Key takeaways

- If you build on Claude, treat the published constitution as the spec for refusals: when a request is declined, check whether it maps to a hard constraint or a guideline conflict, and expect value changes between model versions the way you expect API version changes.
- Upgrade pnpm to 10.28.2 promptly: it fixes symlink handling in `file:` and `git:` dependencies that could let a package read local files such as `/etc/passwd` or SSH keys during install.
- Fastify 5.7.2 switches to a strict RFC 9110 content-type parser; clients that send loosely formatted `Content-Type` headers may start getting rejected, so test legacy integrations before upgrading.
- Node.js 25.4.0 marks `require(esm)` stable, adds `--require-module`, stabilises heap snapshot tooling and speeds up `assert` deep comparisons.
- Prisma 7.3.0 adds a `compilerBuild` option (fast vs small), lets `$queryRaw`/`$executeRaw` bypass the query compiler, and casts BigInt values in JSON aggregations to strings to avoid silent precision loss.
- AI ROI is measurable mainly where AI replaces a deterministic, already-measured system (search ranking, autocomplete); "augment creativity" projects rarely show numbers, which matches PwC finding only 12% of CEOs got both lower costs and higher revenue.
- The issue's rough maths: at about $200k per employee, 30,000 cuts save about $6B a year, around 15% of the $40B datacenter spend; departments with structured, repetitive work are cut first.

## Links

### Headlines

- [Claude's new constitution](https://www.anthropic.com/news/claude-new-constitution) — Anthropic's announcement of the CC0-licensed document that ranks broad safety, ethics, guideline compliance and helpfulness, explains the reasoning behind them and is used to generate training data. (not read: fetch limit)
- [PwC 2026 Global CEO Survey](https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-global-ceo-survey.html) — Survey of 4,454 CEOs: 56% report neither revenue gains nor cost savings from AI, 12% report both, and CEO confidence in revenue growth is at a five-year low. (not read: fetch limit)
- [Amazon plans thousands more corporate job cuts](https://finance.yahoo.com/news/exclusive-amazon-plans-thousands-more-214401937.html) — Reuters report on Amazon's second round of corporate layoffs, bringing the total to about 30,000 across AWS, retail, Prime Video and HR. (not read: fetch limit)

### Tidbits

- [Turning Google Search into a Kafka Event Stream for Many Consumers](https://python.plainenglish.io/turning-google-search-into-a-kafka-event-stream-for-many-consumers-8606f9f543b1) — Treats a search results page as a stream of events (new ads, featured snippets, competitors appearing) published to Kafka for several consumers, instead of only tracking rank changes. (not read: fetch limit)
- [TikTok's US venture to collect precise location data](https://hackr.io/blog/tiktok-location-data-collection-us-users) — The Oracle-backed US entity's new privacy policy adds precise GPS location, records AI prompts and outputs, and extends ad tracking across the web. (not read: fetch limit)
- [149M infostealer credentials exposed](https://www.expressvpn.com/research/149m-infostealer-data-exposed) — Researcher Jeremiah Fowler found about 96GB of unencrypted, unprotected logins (48M Gmail, 17M Facebook, plus .gov and .edu accounts) collected by infostealer malware. (not read: fetch limit)
- [Flaky tests cost us 40 hours a week, we deleted 70%](https://javascript.plainenglish.io/flaky-tests-cost-us-40-hours-week-we-deleted-70-28d19fcd124d) — A team's account of how badly designed tests ate a full engineer-week every week and why removing most of them helped. (not read: fetch limit)
- [NVIDIA allegedly greenlit pirated books for AI training](https://torrentfreak.com/?p=276172) — Expanded class-action filings cite emails in which NVIDIA's data team contacted Anna's Archive about high-speed access for LLM pre-training data. (not read: fetch limit)

### Open source spotlight

- [Reactive Resume](https://github.com/AmruthPillai/Reactive-Resume) — MIT-licensed, self-hostable resume builder with no tracking, real-time preview, drag-and-drop sections and PDF/JSON export. (not read: fetch limit)

### Releases and AI tools

- [Anthropic's original performance take-home](https://anthropic.com/engineering/AI-resistant-technical-evaluations) — Anthropic open-sourced its old performance-engineering take-home; beating 1,487 cycles (Claude Opus 4.5's best at launch) is the bar it mentions. (not read: fetch limit)
- [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) — Open-source speech synthesis family with voice design and fast voice cloning in many languages. (not read: fetch limit)

## Packages and tools

- [next](https://www.npmjs.com/package/next) — React framework; 16.2.0-canary.7 adds a `next-codemod agents-md` command for AI coding agents. · area: web-frameworks
- [nuxt](https://www.npmjs.com/package/nuxt) — Vue framework; 4.3.0 adds layouts in route rules and extends v3 support to 31 July 2026. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Node.js web framework; 5.7.2 uses a strict RFC 9110 content-type parser. · area: web-frameworks
- [Node.js](https://github.com/nodejs/node) — JavaScript runtime; 25.4.0 makes `require(esm)` stable and adds `--require-module`. · area: runtime
- [prisma](https://www.npmjs.com/package/prisma) — TypeScript ORM; 7.3.0 adds `compilerBuild`, a raw-query fast path and BigInt-as-string in JSON aggregations. · area: databases-orms
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation and testing; 1.58 adds a token-efficient CLI mode, timeline in merged reports, and drops macOS 13 WebKit. · area: testing
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 10.28.2 fixes symlink vulnerabilities in `file:`/`git:` dependencies. · area: build-tooling
- [OpenAI Codex](https://github.com/openai/codex) — Coding agent CLI; 0.90.0 adds a network sandbox proxy, MCP connectors, collaboration mode (beta) and ephemeral threads. · area: ai-llm
- [Reactive Resume](https://github.com/AmruthPillai/Reactive-Resume) — Open-source, self-hostable resume builder. · area: utilities
- [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) — Open-source text-to-speech models with voice cloning. · area: ai-llm

## Worth learning next

- Supply-chain hardening for Node installs (pnpm/npm lifecycle scripts, `file:`/`git:` dependencies, lockfile review).
- Designing AI features with a measurable baseline so ROI can be shown, for example replacing a ranking or routing step and A/B testing it.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/ai-still-cant-prove-value-companies
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bfecb5ddece4e2)
