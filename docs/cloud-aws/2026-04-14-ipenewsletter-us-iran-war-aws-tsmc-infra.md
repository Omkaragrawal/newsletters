---
title: "How the US-Iran War is Breaking AWS, TSMC, and All Our Infra"
source: "Last Week in Plain English"
date: 2026-04-14
topic: cloud-aws
tags: [data-centers, geopolitics, supply-chain, multi-region, releases]
link: "https://ipenewsletter.substack.com/p/how-the-us-iran-war-is-breaking-aws"
gmail_thread: "19d8b56329697509"
---

## Summary

Sunil's weekly argues that the cloud's promise of abstracting away physical infrastructure is failing on three fronts. Iranian strikes reportedly took AWS zones in Bahrain and Dubai fully offline and Iran named an AI data center in Abu Dhabi as a target, raising the legal question of when dual-use data centers become military objectives. The war also cut off about a third of the world's helium, which chip fabs cannot do without, and US communities are pushing back on data centers' power demand despite a voluntary industry pledge. Tidbits and a release roundup follow (Bun 1.3.12, pnpm 11 RC, Prisma 7.7, Turborepo, React and Astro patches, OpenCode, oMLX).

## Key takeaways

- Regions can go "hard down" with no recovery timeline for physical, not software, reasons; workloads that matter need multi-region failover and you should know which region your data and dependencies live in.
- Under international humanitarian law, infrastructure mixing civilian and military use can be treated as a military objective as a whole, which puts hyperscaler data centers used for defence work at risk.
- Helium has no substitute in chip fabrication (cooling lithography, inert atmospheres for etching, clean rooms); Qatar's Ras Laffan supplies nearly a third of it, spot prices doubled, and most fabs hold under three months of stock.
- Power is the next bottleneck: global data-center use heads past 1,000 TWh in 2026, US demand may go from 80 GW (2025) to 150 GW (2028), PJM expects a 6 GW shortfall by 2027, transformer lead times are 2 to 4 years, and at least 11 states are weighing data-center moratoriums.
- An odd production bug: Spanish court orders let La Liga block Cloudflare IP ranges during matches, so `docker pull` fails with x509 errors whenever football is on.
- Releases worth noting: Bun 1.3.12 adds `Bun.WebView` headless browser automation and an in-process `Bun.cron()`; pnpm 11 RC is ESM-only, needs Node 22+, delays installs of newly published packages and blocks lifecycle scripts by default; Prisma 7.7 adds `prisma bootstrap` for one-step project setup.

## Links

### Headlines

- Iran's strikes on AWS data centers show tech infrastructure is now a war target — Reports of AWS zones in Bahrain and Dubai going fully unavailable and of an explicit threat against a large AI data center in Abu Dhabi (not read: failed; tracking link only).
- Dual-use infrastructure as a military objective — Legal analysis that servers carrying both civilian and military workloads can be targeted in their entirety (not read: failed; tracking link only).
- NBER study on how people use ChatGPT — Source for ChatGPT's ~700M weekly users, mostly for information and decisions (not read: failed; tracking link only).
- The Strait of Hormuz is choking the helium supply chips need — Reporting on Ras Laffan going offline and fabs rationing helium (not read: failed; tracking link only).
- [TSMC](https://www.tsmc.com/) — The foundry making about 90% of advanced chips, exposed through Taiwan's dependence on imported energy (not read: fetch limit).
- Big Tech's "Ratepayer Protection Pledge" — The White House signing where Microsoft, Meta, OpenAI and Amazon promised to self-supply power and pay for grid upgrades, with no enforcement (not read: failed; tracking link only).
- Data-center electricity, PJM shortfall and Gartner's forecast that power shortages will constrain 40% of AI data centers by 2027 — Sources behind the grid numbers (not read: failed; tracking links only).
- States considering data-center bans, and local revolts from Pennsylvania to Utah — Reporting on the political backlash (not read: failed; tracking links only).

### Tidbits

- Five free open-source MCP servers for Claude and Cursor — A guide covering browser DevTools debugging, web extraction, document-to-Markdown, version-specific docs and structured reasoning servers (not read: failed; tracking link only).
- Claude mislabelling its own internal messages as user input near context limits — A report of the model blaming the user for instructions it gave itself (not read: failed; tracking link only).
- OpenAI backing a bill to limit AI labs' liability — Labs would be shielded unless they acted intentionally or recklessly and published safety reports (not read: failed; tracking link only).
- Microsoft suspending developer accounts of WireGuard, VeraCrypt and MemTest86 — Silent suspensions that blocked signed Windows updates (not read: failed; tracking link only).
- [Docker pull fails in Spain: the football Cloudflare block explained](https://dev.to/onsen/docker-pull-fails-in-spain-the-football-cloudflare-block-explained-el) — Write-up of La Liga's court-approved Cloudflare IP blocking breaking Docker image pulls during matches (not read: fetch limit).

### Releases

- [Bun v1.3.12](https://bun.com/blog/bun-v1.3.12) — Built-in `Bun.WebView` headless browser automation, `Bun.cron()` scheduler, big speedups (URLPattern up to ~2.3x, string/ANSI ops up to ~11x) and a JavaScriptCore upgrade (not read: fetch limit).
- [pnpm releases](https://github.com/pnpm/pnpm/releases) — 11.0.0-rc.0: ESM-only, Node 22+, supply-chain defaults (delayed installs of new versions, lifecycle scripts blocked unless allowed), SQLite-backed store, moving away from `.npmrc` (not read: fetch limit).
- [Prisma releases](https://github.com/prisma/prisma/releases) — 7.7.0 adds `prisma bootstrap`, which detects project state and runs init, database linking, dependency install, migrations, client generation and seeding in one guided step (not read: fetch limit).
- [Turborepo releases](https://github.com/vercel/turborepo/releases) — v2.9.5 detects circular dependencies across package boundaries and speeds up remote caching (not read: fetch limit).
- [React releases](https://github.com/facebook/react/releases) — 19.2.5, 19.1.6 and 19.0.5 add more cycle protections in React Server Components (not read: fetch limit).
- [Astro releases](https://github.com/withastro/astro/releases) — 6.1.5 fixes a `<Picture>` build failure, a streaming block in `<Fragment>` and UnoCSS in dev mode (not read: fetch limit).
- Supabase April 2026 update — Open-sources the Multigres Kubernetes operator for Postgres orchestration and opens GitHub integration to all plans (not read: failed; tracking link only).
- [OpenCode](https://github.com/sst/opencode) — v1.4.3 fixes OpenAI OAuth agent creation, keeps output of interrupted Bash commands and adds fast model variants (not read: fetch limit).
- [oMLX releases](https://github.com/jundot/omlx/releases) — Local inference server for Apple Silicon adding an experimental DFlash speculative decoding engine claimed at 3 to 4x faster generation (not read: fetch limit).
- mdpdf — Open-source spotlight: a small C CLI that turns Markdown into compact PDFs using standard fonts, with zlib as its only dependency (not read: failed; tracking link only).

## Packages and tools

- [bun](https://www.npmjs.com/package/bun) — JavaScript runtime; 1.3.12 adds Bun.WebView and Bun.cron() · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 11 RC is ESM-only with stricter supply-chain defaults · area: build-tooling
- [prisma](https://www.npmjs.com/package/prisma) — ORM; 7.7 adds `prisma bootstrap` · area: databases-orms
- [turbo](https://www.npmjs.com/package/turbo) — Turborepo monorepo build system; 2.9.5 adds cycle detection · area: build-tooling
- [react](https://www.npmjs.com/package/react) — UI library; RSC cycle-protection patches · area: frontend-ui
- [astro](https://www.npmjs.com/package/astro) — Web framework; 6.1.5 build and streaming fixes · area: frontend-ui
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent · area: ai-llm
- [oMLX](https://github.com/jundot/omlx) — Apple Silicon LLM inference server with speculative decoding · area: ai-llm
- [Supabase](https://supabase.com/) — Postgres platform; open-sourced Multigres operator · area: databases-orms

## Worth learning next

- Multi-region and multi-cloud failover patterns on AWS, and how to test a full region loss.
- pnpm's new supply-chain defaults (minimum release age, blocked lifecycle scripts) and how to adopt them in Node.js projects.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/how-the-us-iran-war-is-breaking-aws
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8b56329697509)
