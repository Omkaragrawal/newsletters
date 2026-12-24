---
title: "How Google, Meta, and FOSS Are Learning to Work Differently"
source: "Last Week in Plain English"
date: 2026-01-06
topic: engineering-career
tags: [tech-careers, ai-agents, open-source, release-notes, performance]
link: "https://ipenewsletter.substack.com/p/how-google-meta-and-foss-are-learning"
gmail_thread: "19b92a5e2e1d9fe1"
---

## Summary

Issue #235 of Sunil Sandhu's weekly roundup. The headlines: a fifth of Google's 2025 AI engineering hires were former employees, many from the 2023 layoffs; Meta bought the agent startup Manus for over $2 billion, a bet on the execution layer rather than the model; and Stardew Valley's developer gave $125,000 plus monthly support to the MonoGame framework, which the author uses to argue that paying for open-source infrastructure should be normal. Tidbits cover how search engines differ, Meta's scam-ad playbook, a weather service run from a €4 FreeBSD VPS, Python performance numbers and AI "workslop". The release section rates upgrades for react-three-fiber, react-hook-form, SWC, drizzle-orm, pnpm and Qwen-Image.

## Key takeaways

- Leave jobs without burning bridges: Google's boomerang rehires show exits can become leverage when other paths stall, and big-company infrastructure (TPUs, internal tooling, budget) still draws people back.
- Manus reached about $100M ARR in eight months by orchestrating existing models (planning, tools, retries, memory); the author's read is that the execution layer, UX and distribution now matter more than owning the model.
- Funding open source openly (donations, monthly support) is how frameworks last decades instead of burning out maintainers.
- pnpm 10.27 adds a project registry so `pnpm store prune` can safely garbage-collect the global virtual store, and moves unscoped packages under an `@` directory (semi-breaking).
- drizzle-orm 1.0.0-beta.8 adds a skip-column option to `drizzle-seed`, syncs Postgres sequences after seeding and switches the uuid generator to v4 (breaking, revertible); it's still a pre-release.
- Know your runtime's costs: on CPython 3.14 an attribute read is about 14 ns, while a plain class instance with five attributes takes 694 bytes versus 212 with `__slots__`.
- A small, well-designed stack goes far: one €4 VPS with a jail per country serves forecasts for thousands of cities with headroom to spare.

## Links

### Headlines

- [Quite a few of the AI software engineers hired by Google in 2025 were ex-employees](https://techradar.com/pro/quite-a-few-of-the-ai-software-engineers-hired-by-google-in-2025-were-actually-ex-employees) — Citing CNBC, about one in five of Google's 2025 AI engineering hires were boomerangs, up from earlier years, from an alumni pool enlarged by the 12,000 cuts in early 2023.
- [Meta just bought Manus](https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about/) — Meta pays about $2B for the Singapore-based agent startup, keeps it running, plans to bring its agents into its apps and says all Chinese ownership ends.
- [Manus passes $100M ARR](https://manus.im/blog/manus-100m-arr) — Manus reports over $100M ARR eight months after launch, a run rate above $125M, 147 trillion tokens processed and more than 80 million virtual computers created.
- [Eric Barone's $125,000 donation to MonoGame](https://www.pcgamer.com/games/eric-barone-makes-usd125-000-donation-to-the-c-framework-stardew-valley-uses-as-well-as-an-ongoing-monthly-commitment-in-what-the-team-behind-it-calls-an-extraordinary-show-of-support) — The Stardew Valley developer funds the open-source C# framework his game has used since leaving XNA in 2021, with an ongoing monthly pledge.

### TidBits

- [Why Google, Bing, DuckDuckGo and Yandex show different results for the same query](https://javascript.plainenglish.io/why-google-bing-duckduckgo-yandex-show-different-results-for-the-same-query-2026-f82c02b1366c) — Compares 1,630 results across four engines: Google favours institutional sources on high-stakes queries, Bing concentrates on a few big sites, DuckDuckGo shows many aggregators, Yandex is the most varied, and only 2 to 3 percent of domains appear on all four.
- [Meta created a playbook to fend off pressure to crack down on scammers](https://interaksyon.philstar.com/trends-spotlights/2026/01/07/307185/meta-created-playbook-to-fend-off-pressure-to-crack-down-on-scammers-documents-show/) — Reuters' reporting from internal documents: Meta worked to delay advertiser-verification rules and hid scam ads from Ad Library searches that regulators used, which Meta disputes.
- [FediMeteo: how a tiny €4 FreeBSD VPS became a global weather service](https://it-notes.dragas.net/2025/02/26/fedimeteo-how-a-tiny-freebsd-vps-became-a-global-weather-service-for-thousands/) — One BastilleBSD jail per country runs the snac ActivityPub server; a Python script pulls Open-Meteo data and cron posts forecasts every six hours to 3,602 cities in 42 countries on about 500 MB of RAM.
- [Python numbers every programmer should know](https://mkennedy.codes/posts/python-numbers-every-programmer-should-know/) — Timing and memory benchmarks for common operations on CPython 3.14, from 14 ns attribute reads to 3.6 µs SQLite primary-key selects and the memory saved by `__slots__`.
- [AI "workslop" sabotages productivity](https://www.axios.com/2025/09/24/ai-workslop-workplace-efficiency-study) — A survey of 1,150 US desk workers: 40 percent received polished-looking but empty AI work in the past month, each case cost nearly two hours, and 18 percent admitted sending it.

### Open source spotlight

- [Introducing GitDocs AI](https://dev.to/abhas_kumar_/introducing-gitdocs-ai-supercharge-your-github-repositories-with-ai-powered-documentation-2l0o) — The maker's post on a tool that connects to a GitHub repo, generates or improves the README and pushes it back; the issue adds that it uses a GitHub App with webhook syncs, Inngest background jobs, Next.js, tRPC and Prisma on Postgres.

### Latest releases

- [@react-three/fiber 9.5.0](https://newreleases.io/project/npm/@react-three/fiber/release/9.5.0) — Adds React 19.2 support including Activity, by bundling its own copy of the reconciler to avoid a mid-v9 breaking change.
- [react-hook-form 7.70.0](https://newreleases.io/project/npm/react-hook-form/release/7.70.0) — Mostly fixes: field-array ghost elements with `keepDirtyValues`, invalid dates, branded types in `DeepPartial`, native validation focus, plus a watch type improvement.
- [SWC changelog](https://github.com/swc-project/swc/blob/main/CHANGELOG.md) — For 1.15.8 the issue lists quieter output, more build-time evaluation in the minifier, more conservative IIFE rewriting and a faster parser. (not read: failed)
- [drizzle-orm 1.0.0-beta.8](https://newreleases.io/project/github/drizzle-team/drizzle-orm/release/v1.0.0-beta.8) — Seeding gains column skipping and min/max bounds for time generators, Postgres sequences are synced after seeding, and the uuid generator moves to v4.
- [pnpm 10.27](https://pnpm.io/blog/releases/10.27) — Adds `trustPolicyIgnoreAfter`, a project registry that lets `pnpm store prune` clean the global virtual store safely, and moves unscoped packages under an `@` directory.
- [Qwen-Image-2512](https://www.alibabacloud.com/blog/qwen-image-2512-finer-details-greater-realism_602772) — Alibaba's update to its open image model with more realistic people, finer natural detail and better text rendering than the August release.

## Packages and tools

- [@react-three/fiber](https://www.npmjs.com/package/@react-three/fiber) — React renderer for three.js; 9.5.0 supports React 19.2 and Activity by bundling the reconciler · area: frontend-ui
- [react-hook-form](https://www.npmjs.com/package/react-hook-form) — Form state and validation for React; 7.70.0 is a bug-fix release · area: frontend-ui
- [@swc/core](https://www.npmjs.com/package/@swc/core) — Rust-based JS/TS compiler and minifier; 1.15.8 tightens minification and speeds up parsing · area: build-tooling
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM; 1.0.0-beta.8 fixes libSQL, Zod v4 UUID and enum issues · area: databases-orms
- [drizzle-seed](https://www.npmjs.com/package/drizzle-seed) — Seeding tool for Drizzle; adds ignored columns in `refine()` and syncs Postgres serial sequences · area: databases-orms
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 10.27 adds garbage collection for the global virtual store · area: build-tooling
- [Qwen-Image](https://github.com/QwenLM/Qwen-Image) — Alibaba's open text-to-image model; build 2512 improves realism and text rendering · area: ai-llm
- [MonoGame](https://monogame.net/) — Open-source C# game framework behind Stardew Valley and Celeste · area: frontend-ui
- [snac](https://codeberg.org/grunfink/snac2) — Minimal ActivityPub server used to publish FediMeteo's forecasts · area: http-networking
- [BastilleBSD](https://bastillebsd.org/) — FreeBSD jail manager, one jail per country in FediMeteo · area: devops-infra
- [Open-Meteo](https://open-meteo.com/) — Free weather API that supplies FediMeteo's data · area: utilities
- [Inngest](https://www.inngest.com/) — Background job and workflow platform GitDocs uses for async generation · area: messaging-queues
- [tRPC](https://www.npmjs.com/package/@trpc/server) — End-to-end typed APIs for TypeScript, part of the GitDocs stack · area: web-frameworks
- [Prisma](https://www.npmjs.com/package/prisma) — TypeScript ORM used by GitDocs with PostgreSQL · area: databases-orms

## Worth learning next

- Try `pnpm store prune` behaviour with the global virtual store on a monorepo, and read the trust-policy settings for supply-chain safety.
- Track Drizzle 1.0 if you're choosing an ORM for a new Node.js service; compare its seeding and migration story with Prisma.
- Use the FediMeteo design (jails, cron, a tiny server) as a reminder to size infrastructure from load numbers before reaching for Kubernetes.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/how-google-meta-and-foss-are-learning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b92a5e2e1d9fe1)
