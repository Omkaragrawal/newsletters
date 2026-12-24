---
title: "JavaScript Weekly #798: Shipping less JavaScript with Baseline"
source: "JavaScript Weekly"
date: 2026-08-12
topic: nodejs
tags: [javascript, typescript, migrations, nodejs-releases, durable-objects, mcp]
link: "https://javascriptweekly.com/issues/798"
gmail_thread: "19ff25f1c13d2faa"
---

## Summary

JavaScript Weekly #798, the last before a two-week summer break. The lead items are Yelp's multi-year migration of 1.4 million lines from Flow to TypeScript and Cloudflare's Kitesurf, an agent-first browser engine running in V8 isolates. Releases include Node.js 26.7.0, Deno 2.9.5 with an experimental QuickJS backend, SolidStart v2 and the pnpm 12 Rust rewrite as a release candidate. Articles cover auditing dependencies against Baseline to ship less JavaScript, jsDelivr's CommonJS-to-ESM conversion, progressive enhancement inside JS, and agent-driven issue triage at Astro; tools include Deno's self-hosted Durable Objects (celld), vlt 1.0 and TanStack Table v9.

## Key takeaways

- Yelp's Flow-to-TypeScript move (1.4M lines, type coverage 83% to 96%) is best read as a playbook for any long migration, not just a Flow story.
- Before replacing a dependency with a platform API, audit it by cluster (Intl, HTTP, UI primitives, lodash) and check the bundle: a swap like Day.js to Temporal can make it bigger, not smaller.
- Node.js 26.7.0 adds `--test-coverage-include-all` (count files no test touched), FFI and SQLite crash fixes, and initial Perfetto tracing support.
- MCP's 2026-07-28 spec is stateless: no sticky sessions or open streams, which simplifies load balancing MCP servers behind ordinary HTTP infrastructure.
- celld self-hosts the Workers plus Durable Objects model on V8, SQLite and Litestream LTX, coordinating through an S3 bucket with no consensus layer.
- A 12-year-old weak PRNG in crypto-js was exploited to drain wallets, but only for secrets generated with pre-4.0.0 (2020) releases; never use non-CSPRNG libraries for key material.
- Users can interact before JS loads on slow connections; bind a handler early and replay the user's intent once the app is ready.

## Links

### Featured

- [Migrating a large Flow monorepo to TypeScript](https://engineeringblog.yelp.com/2026/08/migrating-a-large-flow-monorepo-to-typescript.html) — Yelp's write-up of moving 1.4M lines off Flow over several years, raising type coverage from 83% to 96%, framed as lessons for running long migrations. (not read: fetch limit)
- [Optimizing our build times by migrating from webpack to Rspack](https://engineeringblog.yelp.com/2026/05/optimizing-our-build-times-by-migrating-from-webpack-to-rspack.html) — Yelp's earlier post on cutting build times by switching bundlers. (not read: fetch limit)
- [Kitesurf: Cloudflare's agent-first browser in V8 isolates](https://blog.cloudflare.com/kitesurf/) — A browser engine on Workers with one isolate per page, aimed at agents; uses 3-7x less CPU and memory than Chromium but is slower; in beta, to be open sourced. (not read: fetch limit)

### In brief

- [What's different in pnpm 12](https://pnpm.io/blog/whats-different-in-pnpm-12) — The Rust rewrite of pnpm reaches release candidate with only three behavioural differences from pnpm 11. (not read: fetch limit)
- [Bun 1.4 teaser on X](https://x.com/bunjavascript/status/2085921831819858431) — Bun 1.4 keeps being previewed and is expected soon. (not read: failed)
- [Riemann zeta research (Anthropic)](https://www.anthropic.com/research/riemann-zeta) — Anthropic research page the newsletter jokingly links as the Bun creator's distraction. (not read: fetch limit)
- [I'll bloom: crypto-js weak PRNG investigation](https://www.coinspect.com/blog/ill-bloom-investigation/) — Coinspect traces wallet drains to a weak random generator in old crypto-js releases (before 4.0.0). (not read: fetch limit)

### Releases

- [Deno 2.9.5](https://github.com/denoland/deno/releases/tag/v2.9.5) — Patch release adding an experimental QuickJS backend. (not read: fetch limit)
- [Deno PR: QuickJS backend for deno compile and deno desktop](https://github.com/denoland/deno/pull/36194) — The pull request introducing the experimental QuickJS engine option. (not read: fetch limit)
- [Node.js 26.7.0 (Current)](https://nodejs.org/en/blog/release/v26.7.0) — Adds `--test-coverage-include-all`, FFI and SQLite crash fixes, and initial Perfetto tracing. (not read: fetch limit)
- [SolidStart v2](https://github.com/solidjs/solid-start/discussions/2281) — Major release of SolidJS's meta-framework, its answer to Next.js and SvelteKit. (not read: fetch limit)
- [Preact 11 release candidate](https://github.com/preactjs/preact/releases/tag/11.0.0-rc.0) — First RC of the next major Preact. (not read: fetch limit)
- [Astro 7.2](https://astro.build/blog/astro-720/) — Minor release of the Astro web framework. (not read: fetch limit)

### Articles and videos

- [How Baseline can help you ship less JavaScript](https://www.smashingmagazine.com/2026/08/how-baseline-can-help-ship-less-javascript/) — A repeatable dependency audit: group deps into clusters, ask set questions before deleting, and watch for swaps (Day.js to Temporal) that grow the bundle. (not read: fetch limit)
- [Making more npm packages work with jsDelivr ESM mode](https://www.jsdelivr.com/blog/making-more-npm-packages-work-with-jsdelivr-esm/) — Technical tour of converting npm packages to browser ESM via the `/+esm` endpoint and the CommonJS patterns that make it hard. (not read: fetch limit)
- [Progressive enhancement inside of JavaScript](https://remysharp.com/2026/08/05/progressive-enhancement-inside-of-javascript) — A slow train connection shows users acting before JS loads; the fix is to bind a handler early and replay the intent later. (not read: fetch limit)
- [How the Astro team built a "software factory" to slash its issue count](https://blog.cloudflare.com/astro-issue-triage/) — Agent-driven triage took Astro from over 200 open issues to 30. (not read: fetch limit)
- [Debugging stuck Node.js processes](https://engineering.myhoai.com/posts/debugging-stuck-node-js-processes/) — A technique for catching event-loop blockers that never yield. (not read: fetch limit)
- [Stop reviewing diffs. Start reviewing systems](https://www.youtube.com/watch?v=Xs-U7SY2uNE) — Kent C. Dodds talk on reviewing system behaviour rather than line diffs. (not read: failed)

### Code and tools

- [celld: Durable Objects on your own S3 bucket](https://celld.dev/) — Deno's self-hosted take on Workers and Durable Objects, using V8, SQLite and Litestream LTX coordinated through S3 with no consensus layer. (not read: fetch limit)
- [Hacker News discussion on celld](https://news.ycombinator.com/item?id=49190321) — Thread where the Durable Objects creator says celld is ahead of Cloudflare's own self-hosting efforts. (not read: fetch limit)
- [vlt 1.0](https://www.vlt.io/blog/1-0) — Drop-in npm alternative whose `vlt query` uses 60+ CSS-like selectors over the dependency graph, half security related, plus hosted private registries. (not read: fetch limit)
- [Announcing TanStack Table v9](https://tanstack.com/blog/announcing-tanstack-table-v9) — Tree-shakeable architecture, state moved to TanStack Store, and memory wins for large datasets. (not read: fetch limit)
- [TanStack Table v9 reactivity](https://tanstack.com/blog/tanstack-table-v9-reactivity) — Deeper post on the fine-grained reactivity model. (not read: fetch limit)
- [TanStack Table v9 memory performance](https://tanstack.com/blog/tanstack-table-v9-memory-performance) — Deeper post on the memory improvements. (not read: fetch limit)

### Elsewhere in the ecosystem

- [js1024 2026 results](https://js1024.fun/results/2026) — Winners of the 1KB JavaScript code-golf contest, led by Skydreams, a Super Monkey Ball-like demo. (not read: fetch limit)
- [Skydreams demo](https://js1024.fun/demos/2026/25/bar) — The winning entry. (not read: fetch limit)
- [Skydreams readable source](https://js1024.fun/demos/2026/25/source) — The unminified source showing the techniques used. (not read: fetch limit)
- [Docker Sandboxes](https://www.docker.com/products/docker-sandboxes/) — Free way to run coding agents in their own microVMs with a Docker daemon inside. (not read: fetch limit)
- [MCP 2026-07-28 spec](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — The MCP spec goes stateless, removing sticky sessions and open streams. (not read: fetch limit)
- [MCP v2 (Cloudflare)](https://blog.cloudflare.com/mcp-v2/) — Cloudflare's explanation of what changed in the stateless MCP spec and how to migrate. (not read: fetch limit)
- [scriptc](https://scriptc.dev/) — Experimental TypeScript-to-native compiler from Vercel Labs; `--dynamic` runs unsupported parts in a bundled QuickJS. (not read: fetch limit)
- [State of CSS 2026 results](https://2026.stateofcss.com/en-US/) — Results of this year's CSS developer survey. (not read: fetch limit)

## Packages and tools

- [Flow](https://flow.org/) — Meta's static type checker for JavaScript, which Yelp migrated away from. · area: build-tooling
- [Rspack](https://rspack.dev/) — Rust-based webpack-compatible bundler Yelp adopted for faster builds. · area: build-tooling
- [Kitesurf](https://kitesurf.cloudflare.app/) — Cloudflare's agent-first browser engine in V8 isolates (beta). · area: ai-llm
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; v12 is a Rust rewrite now in release candidate. · area: build-tooling
- [Bun](https://bun.sh/) — JavaScript runtime and toolkit; 1.4 expected soon. · area: runtime
- [crypto-js](https://www.npmjs.com/package/crypto-js) — Crypto library whose pre-4.0.0 releases had a weak PRNG exploited to drain wallets. · area: security
- [Deno](https://github.com/denoland/deno) — Runtime; 2.9.5 adds an experimental QuickJS backend for deno compile and desktop. · area: runtime
- [Node.js](https://nodejs.org/en/blog/release/v26.7.0) — 26.7.0 adds --test-coverage-include-all, FFI and SQLite fixes, and Perfetto tracing. · area: runtime
- [SolidStart](https://www.npmjs.com/package/@solidjs/start) — SolidJS meta-framework; v2 released. · area: web-frameworks
- [Preact](https://www.npmjs.com/package/preact) — Lightweight React alternative; 11.0 release candidate. · area: frontend-ui
- [Astro](https://www.npmjs.com/package/astro) — Content-focused web framework; 7.2 released. · area: web-frameworks
- [Motion](https://motion.dev/) — Animation library; 13.1 released. · area: frontend-ui
- [Day.js](https://www.npmjs.com/package/dayjs) — Small date library, the example where swapping to Temporal can grow bundles. · area: utilities
- [jsDelivr](https://www.jsdelivr.com/) — CDN serving npm packages, with a /+esm endpoint converting them to browser ESM. · area: build-tooling
- [celld](https://github.com/denoland/celld) — Self-hosted Durable Objects on V8, SQLite and S3. · area: devops-infra
- [hucre](https://github.com/productdevbook/hucre) — Zero-dependency, tree-shakeable spreadsheet read/write engine; 1.0 supports images, hyperlinks, password protection and pivot tables. · area: utilities
- [vlt](https://www.vlt.io/blog/1-0) — npm alternative with CSS-like dependency-graph queries; 1.0 released. · area: build-tooling
- [TanStack Table](https://www.npmjs.com/package/@tanstack/table-core) — Headless table library; v9 is tree-shakeable with TanStack Store state. · area: frontend-ui
- [TanStack Store](https://tanstack.com/store/latest) — Fine-grained reactive store now backing TanStack Table state. · area: frontend-ui
- [devalue](https://www.npmjs.com/package/devalue) — Svelte's richer JSON.stringify for more JS types; 5.9 released. · area: utilities
- [svelte-select](https://www.npmjs.com/package/svelte-select) — Select/autocomplete component; 6.0 requires Svelte 5. · area: frontend-ui
- [fuzzysort](https://www.npmjs.com/package/fuzzysort) — Fast, small fuzzy search with ranking and custom scoring; 4.0 released. · area: utilities
- [GTKX](https://github.com/gtkx-org/gtkx) — Build native GTK4 desktop apps with React and TypeScript; 1.0 released. · area: frontend-ui
- [Belgie](https://mplemay.github.io/belgie/) — Embeds a permissioned Deno runtime in Python; 0.40 released. · area: runtime
- [Docker Sandboxes](https://www.docker.com/products/docker-sandboxes/) — Free microVM sandboxes for running coding agents with Docker inside. · area: devops-infra
- [scriptc](https://scriptc.dev/) — Experimental TypeScript-to-native compiler from Vercel Labs. · area: build-tooling

## Worth learning next

- Planning a long codebase migration (codemods, coverage targets, incremental rollout) for a large Node/TypeScript monorepo.
- Diagnosing event-loop blockers in Node.js (async hooks, `--cpu-prof`, Perfetto traces).
- What stateless MCP means for hosting MCP servers behind load balancers.

## Source

- Issue on the web: https://javascriptweekly.com/issues/798
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff25f1c13d2faa)
