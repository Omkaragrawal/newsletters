---
title: "The Pulse: Cloudflare rewrites Next.js as AI rewrites commercial open source"
source: "The Pragmatic Engineer"
date: 2026-03-05
topic: llm-usage
tags: [ai-coding-agents, open-source, nextjs, vite, testing, ai-refactoring]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-cloudflare-rewrites-nextjs"
gmail_thread: "19cbf328612c4216"
---

## Summary

A free re-run of a Pulse issue about Cloudflare's vinext: one engineer using the OpenCode agent and Claude Opus 4.5 reimplemented the Next.js public API on top of Vite in about a week, for roughly $1,100 in tokens. The point is that Next.js build output is a proprietary, undocumented format that favours Vercel hosting; swapping Turbopack for Vite gives a standard output that deploys to Cloudflare Workers. Gergely weighs the hype (vinext is experimental, its "production" customer is a low-traffic beta site) against the real lesson: a well-documented API plus a comprehensive test suite is now enough for an agent to rewrite a large project, which weakens code as a moat for commercial open source.

## Key takeaways

- A comprehensive public test suite is effectively a spec an agent can rebuild from: vinext covers about 94% of the Next.js API in about 67k lines versus about 194k in the Next.js core, built in one engineer-week.
- AI speed-ups are huge (about 100x here) on tasks where correctness can be checked by tests, versus about 10% self-reported average gains on open-ended work; invest in tests to make agents productive.
- Read vendor launch posts to the end: "customers in production" turned out to mean one beta site, and Vercel's security criticism of the vibe-coded rewrite is fair.
- Possible defences for commercial open source: private test suites (SQLite keeps its TH3 suite closed and sells it), smaller open core, paid support, community, and owning infrastructure.
- Vendors will ship "migration agents": vinext includes an agent skill (`npx skills add cloudflare/vinext`) that migrates a Next.js project when you ask your coding tool to.
- Cheap rewrites and fork-syncing may be good news for non-commercial open source, with more forks and ports to other languages.

## Links

- [The Pulse #164 (original paid issue)](https://newsletter.pragmaticengineer.com/p/the-pulse-164-nextjs) — The paid-subscriber version this free issue reproduces (not read: fetch limit)
- [Post on X about the rewrite](https://x.com/dok2001/status/2026386974580330830) — Social post from the announcement thread (not read: failed)
- [You should know this before choosing Next.js](https://eduardoboucas.com/posts/2025-03-25-you-should-know-this-before-choosing-nextjs/) — A Netlify engineer argues that Next.js build output is undocumented and changes without notice, so non-Vercel hosts build on unstable internals (not read: fetch limit)
- [State of JS 2025: libraries](https://2025.stateofjs.com/en-US/libraries/) — Survey results the issue uses to rank build tools, with Vite the most popular choice for new projects (not read: fetch limit)
- [Anthropic acquires Bun](https://newsletter.pragmaticengineer.com/i/180722007/anthropic-acquires-javascript-runtime-bun) — Earlier Pulse item on Anthropic buying the Bun team in December, partly to speed up Claude Code (not read: fetch limit)
- [vinext announcement](https://blog.cloudflare.com/vinext/) — Cloudflare's post: a Vite-based drop-in replacement for Next.js that deploys to Workers, claiming up to 4x faster builds and 57% smaller client bundles, with an "experimental" status section far down the page (not read: fetch limit)
- [cloudflare/vinext](https://github.com/cloudflare/vinext) — The repo, including the migration agent skill (not read: fetch limit)
- [Guillermo Rauch on X](https://x.com/rauchg/status/2026864132423823499) — Vercel's CEO criticising vinext as insecure vibe-coded work (not read: failed)
- [Matthew Prince on X](https://x.com/eastdakota/status/2026389179345916255) — Cloudflare's CEO promoting vinext (not read: failed)
- [CEOs scrap (earlier Pulse)](https://newsletter.pragmaticengineer.com/i/160004343/ceos-scrap) — The March 2025 public spat between the two CEOs during a Next.js CVE (not read: fetch limit)
- [Rauch reply on X](https://x.com/rauchg/status/1903590962498326771) — Part of that 2025 exchange about security (not read: failed)
- [Prince cartoon on X](https://x.com/eastdakota/status/1903690805576909227) — Cloudflare's CEO implying it dwarfs Vercel and Netlify (not read: failed)
- [Vercel raises $300M at $9.3B](https://startupwired.com/2025/10/01/vercel-raises-300-million-reaches-9-3-billion-valuation/) — Report on Vercel's October 2025 valuation (not read: fetch limit)
- [Open source business model struggles: WordPress](https://newsletter.pragmaticengineer.com/i/149770356/2-open-source-business-model-struggles-wordpress) — Earlier analysis of WP Engine free-riding on WordPress R&D (not read: fetch limit)
- [How SQLite is tested](https://sqlite.org/testing.html) — SQLite's testing page, including the proprietary TH3 harness (not read: fetch limit)
- [SQLite professional support](https://sqlite.org/prosupport.html) — Paid support and test-suite licensing offered by the SQLite developers (not read: fetch limit)
- [tldraw issue #8082](https://github.com/tldraw/tldraw/issues/8082) — tldraw's announcement that it would move its tests to a closed repo (not read: fetch limit)
- [tldraw follow-up comment](https://github.com/tldraw/tldraw/issues/8082#issuecomment-3964650501) — The clarification that the announcement was a joke (not read: fetch limit)
- [Data vs hype: how orgs actually win with AI](https://newsletter.pragmaticengineer.com/i/189035949/1-data-vs-hype-how-orgs-actually-win-with-ai) — Laura Tacho's Pragmatic Summit talk on measured AI gains of about 10% (not read: fetch limit)
- [When AI writes almost all code](https://newsletter.pragmaticengineer.com/p/when-ai-writes-almost-all-code-what) — Earlier piece on how Opus 4.5 and GPT-5.2 changed things in December (not read: fetch limit)

## Packages and tools

- [vinext](https://github.com/cloudflare/vinext) — Experimental Vite-based reimplementation of the Next.js API that deploys to Cloudflare Workers · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — Next.js, the most used full-stack React framework, built by Vercel · area: web-frameworks
- [vite](https://www.npmjs.com/package/vite) — Most popular build tool for new web projects; uses esbuild and Rollup · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast Go-based bundler used inside Vite · area: build-tooling
- [rollup](https://www.npmjs.com/package/rollup) — ES module bundler used by Vite for production builds · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Older, slower bundler still common in legacy projects · area: build-tooling
- [Turbopack](https://nextjs.org/docs/app/api-reference/turbopack) — Vercel's Rust bundler for Next.js with a proprietary output format · area: build-tooling
- [Bun](https://bun.com/) — All-in-one JS runtime and bundler, now owned by Anthropic · area: runtime
- [OpenCode](https://opencode.ai/) — Open source coding agent used to build vinext · area: ai-llm
- [SQLite](https://sqlite.org/) — Embedded database famous for its test suite · area: databases-orms

## Worth learning next

- How to write test suites that let coding agents refactor or migrate a Node.js service safely.
- How framework build outputs and adapters work (Next.js output, Vite, Workers) when choosing where to host.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-cloudflare-rewrites-nextjs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cbf328612c4216)
