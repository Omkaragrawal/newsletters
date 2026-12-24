---
title: "Why Node.js Creator Ryan Dahl Is Making Cloudflare Angry"
source: "Last Week in Plain English"
date: 2026-08-18
topic: nodejs
tags: [cloudflare-workers, self-hosting, vendor-lock-in, sqlite, race-conditions, data-centers]
link: "https://ipenewsletter.substack.com/p/why-nodejs-creator-ryan-dahl-is-making"
gmail_thread: "1a014379356a72bf"
---

## Summary

A weekly roundup whose theme is "know what's under your abstractions". The lead story is celld, Ryan Dahl's Apache-2.0, self-hosted reimplementation of Cloudflare's Workers and Durable Objects APIs on S3-compatible storage and Rust's Tokio, and the pricing spat with Cloudflare that followed. It also covers Tailscale's hunt for a 16-year-old SQLite WAL race that corrupted its control-plane databases, and Amazon's 7.65 GW private gas plant for an off-grid AI campus in Texas. An "AI Trust Audit" compares how five models answer "how do I judge whether an open-source alternative is production-ready?", followed by short items (DuckDB 2.0 server mode, Stripe buying OpenRouter, OpenAI's Ultrafast tier).

## Key takeaways

- The Durable Objects model (single-threaded, stateful units with a unique ID and their own SQLite, so data and compute sit together) no longer requires Cloudflare: celld keeps the same API on any S3-compatible store. Dahl's numbers for 100 resident cells: $415/month on Cloudflare vs $49/month on DigitalOcean Spaces plus an 8 GB droplet; Cloudflare replied that objects using WebSocket Hibernation can cost about $20.65/month, so idle behaviour drives the bill.
- Pattern to watch: a vendor proves a primitive in production, then a portable open-source version follows (S3-compatible stores, Kubernetes, now celld).
- The SQLite bug: a WAL checkpoint read the page count, a new write transaction reset the WAL before the copy finished, and the checkpoint kept copying against a stale count, so pages it thought were saved were lost and indexes pointed at nothing. The window was a few instructions wide and only opened under frequent manual checkpointing, which Tailscale used for fast backups. The fix (SQLite 3.51.3) aborts and retries the checkpoint if the WAL was reset underneath it.
- Debugging a rare corruption took a paid SQLite support contract, a custom transaction log and a tracing VFS shim (tmstmpvfs); 19 incidents over six months had no common trigger.
- Judging open-source replacements: write a one-page exit plan before adopting, check the licence and re-licensing risk (single-vendor projects moving to SSPL/BSL), use OpenSSF Scorecard and the OSPS Baseline, and define "production-ready for what" from your own workload.
- Fetchers see different pages: the same MDN URL looked different via plain HTTP, Playwright, Googlebot, Common Crawl, Wayback and LLM tools, so RAG ingestion can silently get stale or partial content.

## Links

### Headlines

- [Node.js creator liberates Durable Objects from Cloudflare with celld](https://theregister.com/devops/2026/08/12/nodejs-creator-liberates-durable-objects-from-cloudflare-with-celld/5286954) — The Register's report on celld, Dahl's cost comparison and Cloudflare's response about hibernating objects. (not read: fetch limit)
- [Durable Objects](https://www.cloudflare.com/product/durable-objects/) — Cloudflare's product page for stateful serverless objects with built-in storage. (not read: fetch limit)
- [Durable Objects WebSocket hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets) — Docs on letting a Durable Object sleep while keeping WebSocket clients connected, which cuts duration charges. (not read: fetch limit)
- [Durable Objects pricing](https://developers.cloudflare.com/durable-objects/platform/pricing) — Cloudflare's pricing for requests, duration and storage. (not read: fetch limit)
- [Amazon behind massive private gas plant for new data centres](https://www.ctvnews.ca/sci-tech/article/amazon-behind-massive-private-gas-plant-for-new-data-centres/) — Amazon confirmed financing the 35-turbine GW Ranch plant in Pecos County, Texas, for an off-grid AI campus, permitted for up to 33M tons of CO2 a year. (not read: fetch limit)
- [Behind-the-meter data centers](https://www.cleanview.co/reports/behind-the-meter-data-centers) — Cleanview's tracker of off-grid data-center power projects found by combining permits with satellite imagery. (not read: fetch limit)
- [How Tailscale helped find the SQLite WAL reset bug](https://tailscale.com/blog/sqlite-wal-reset-bug) — Tailscale's post-mortem of the checkpoint/WAL-reset race, the tracing tools built with the SQLite team and the fix. (not read: fetch limit)
- [Write-Ahead Logging](https://www.sqlite.org/wal.html) — SQLite's docs on WAL mode, where new pages go to a log that checkpoints later copy into the database. (not read: fetch limit)

### AI Trust Audit

- [OpenSSF Scorecard](https://github.com/ossf/scorecard) — Automated checks that score an open-source repo's security practices. (not read: fetch limit)
- [Open Source Project Security Baseline](https://baseline.openssf.org/versions/2026-08-28) — OpenSSF's tiered set of security controls an open-source project should meet. (not read: fetch limit)

### TidBits

- [Why Google, Common Crawl, and ChatGPT See Different Versions of the Same URL](https://javascript.plainenglish.io/why-google-common-crawl-and-chatgpt-see-different-versions-of-the-same-url-41856543e096) — One MDN page fetched eight ways returned different content, a risk for RAG pipelines. (not read: fetch limit)
- [What can we do when AI runs so smoothly that students stop thinking for themselves?](https://ai.plainenglish.io/what-can-we-do-when-ai-runs-so-smoothly-that-students-stop-thinking-for-themselves-32b885a5018f) — An instructor's Skill that makes the AI stop after each step to quiz the student and generate tutorials for gaps. (not read: paywall)
- [Building a Secure Cloud Studio on AWS](https://aws.plainenglish.io/building-a-secure-cloud-studio-how-i-architected-a-locked-down-adobe-creative-aws-environment-fc1ac43d03a6) — A locked-down AWS creative environment: VPN, MFA and Active Directory sign-in, malware scanning of uploads and a default-deny egress allow-list. (not read: fetch limit)
- [Trump crypto firm backs venture selling AI from companies the government calls a security risk](https://decrypt.co/375887/trump-crypto-firm-chinese-ai-government-called-security-risk) — World Liberty Financial's tie-up with WorldClaw, an AI router where about half the models come from flagged Chinese firms. (not read: fetch limit)
- [The ghost citations study](https://semrush.com/blog/the-ghost-citations-study/) — In about 4,000 AI citations, 62% linked a source without naming the brand; ChatGPT cited often but rarely named. (not read: fetch limit)
- [Stripe's $7 billion deal for OpenRouter](https://fortune.com/2026/08/16/stripe-7-billion-deal-ai-firm-openrouter-acquisition/) — Stripe agreed to buy the multi-model API gateway for more than $7B. (not read: fetch limit)
- [Previewing Ultrafast](https://openai.com/index/previewing-ultrafast/) — OpenAI's Ultrafast mode runs GPT-5.6 Sol on Cerebras hardware at up to about 750 tokens per second. (not read: fetch limit)
- [A Preview of DuckDB v2.0](https://duckdb.org/2026/08/17/duckdb-20-highlights.html) — DuckDB 2.0 adds client/server mode, triggers, async I/O, a VARIANT type for semi-structured JSON and a rebuilt SQL parser. (not read: fetch limit)

## Packages and tools

- [celld](https://github.com/denoland/celld) — Self-hosted, Apache-2.0 reimplementation of Cloudflare Workers and Durable Objects on S3-compatible storage, written in Rust. · area: runtime
- [Tokio](https://github.com/tokio-rs/tokio) — Rust async runtime that celld is built on. · area: runtime
- [SQLite](https://www.sqlite.org/) — Embedded SQL database; 3.51.3 ships the WAL-reset race fix. · area: databases-orms
- [DuckDB](https://duckdb.org/) — In-process analytical database; v2.0 adds a server mode. · area: databases-orms
- [OpenRouter](https://openrouter.ai/) — One API gateway to hundreds of AI models, being bought by Stripe. · area: ai-llm
- [OpenSSF Scorecard](https://github.com/ossf/scorecard) — Security health checks for open-source repos. · area: security

## Worth learning next

- Actor-style stateful serverless (Durable Objects, celld) versus a Node.js service with Redis and Kafka: when co-locating state with compute removes cache-consistency work.
- SQLite WAL internals and checkpoint modes, and how to test backup paths for rare races.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/why-nodejs-creator-ryan-dahl-is-making
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a014379356a72bf)
