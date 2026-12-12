---
title: "Node Weekly #643: When worker threads beat processes for Node efficiency"
source: "Node Weekly"
date: 2026-10-08
topic: nodejs
tags: [node-weekly, worker-threads, performance, nodejs-releases, v8, esm]
link: "https://nodeweekly.com/issues/643"
gmail_thread: "1a11c68be3deaa33"
---

## Summary

Booking.com cut the cost of its biggest Node service by 38% by moving its React SSR app from pm2's process cluster to Platformatic Watt with worker threads, then tuning load balancing and V8 garbage collection. Node 26.11 adds a `--process-timeout` flag, virtual tables in `node:sqlite` and `Buffer.stringLength()`, while V8 15.5 lands on main for Node 27 and most ES modules will soon load synchronously. Vite+ 1.0 ships and appears on Node's download page, and Handlebars 4.7.10 fixes two critical injection flaws.

## Key takeaways

- Switching from process-based clustering to worker threads, plus load-balancing and GC tuning, saved Booking.com 38% on its largest Node service.
- Node 26.11 adds `--process-timeout`, `node:sqlite` virtual tables, `Buffer.stringLength()` and promotes Alpine x64 to tier 2; 26.11.1 reverts a docs design that failed to render.
- Objects made with `Object.create(null)` start in V8's slower dictionary mode; create a literal and null its prototype afterwards to stay fast.
- Sizing a thread pool from the CPU count can backfire on machines shared with other processes.
- Handlebars 4.7.10 fixes two critical JavaScript injection flaws in earlier 4.x releases; upgrade now.
- Hono 5.0 RC goes ESM-only, needs Node 22.12+ and splits runtime adapters into separate packages.

## Links

### Featured

- [How Booking.com Cut the Cost of Its Biggest Node.js Service by 38%](https://medium.com/booking-com-development/node-js-at-scale-rebalanced-how-we-cut-cost-by-38-62ce247a3002) — Ilya Malyavin on moving a React SSR service from pm2 processes to Platformatic Watt and worker threads, then tuning load balancing and GC. (summary from the issue)
- [Platformatic Watt quick start](https://docs.platformatic.dev/docs/getting-started/quick-start) — Getting started with Watt, the application server used. (summary from the issue)
- [Node.js 26.11.0 (Current) Released](https://nodejs.org/en/blog/release/v26.11.0) — Antoine du Hamel's notes on `--process-timeout`, `node:sqlite` virtual tables, `Buffer.stringLength()` and Alpine x64 tier 2. (summary from the issue)
- [--process-timeout PR #66138](https://github.com/nodejs/node/pull/66138) — The flag that kills stuck processes. (summary from the issue)
- [node:sqlite virtual tables PR #65787](https://github.com/nodejs/node/pull/65787) — Virtual table support for the built-in SQLite module. (summary from the issue)
- [Buffer.stringLength() PR #66064](https://github.com/nodejs/node/pull/66064) — The new Buffer method. (summary from the issue)
- [Node API docs beta](https://beta.docs.nodejs.org/) — The new docs design that briefly shipped broken. (summary from the issue)
- [Node.js 26.11.1](https://nodejs.org/en/blog/release/v26.11.1) — Reverts to the old docs design while the bug is fixed. (summary from the issue)

### In brief

- [Announcing Vite+ 1.0](https://voidzero.dev/posts/announcing-vite-plus-1-0) — VoidZero's single `vp` command for Node versions, packages and frontend tooling, now an option on Node's download page. (summary from the issue)
- [Node.js download page](https://nodejs.org/en/download) — Where Vite+ now appears. (summary from the issue)
- [Synchronous ESM loading commit](https://github.com/nodejs/node/commit/c89ec290f0f82f544e39e6e5f2eab3b6de2c1cca) — Most ES modules will load synchronously, with the async path kept for top-level await and loader hooks. (summary from the issue)
- [Synchronous ESM loading PR #62530](https://github.com/nodejs/node/pull/62530) — The pull request behind the change. (summary from the issue)
- [V8 15.5 on main (PR #66537)](https://github.com/nodejs/node/pull/66537) — A large jump from Node 26's V8 14.6 ahead of Node 27. (summary from the issue)

### Articles

- [Optimizing Objects with null Prototypes](https://adventures.nodeland.dev/archive/optimizing-objects-with-null-prototypes/) — Matteo Collina shows how to get null-prototype objects without V8's dictionary-mode slowdown. (summary from the issue)
- [I Tested 11 HTTP Resilience Libraries](https://blog.gaborkoos.com/posts/2026-10-04-I-Tested-11-Http-Resilience-Libraries/) — Gabor Koos compares how fetch wrappers handle retries, timeouts and cancellation. (summary from the issue)
- [ffetch](https://github.com/fetch-kit/ffetch) — The author's own fetch wrapper. (summary from the issue)
- [Ky](https://github.com/sindresorhus/ky) — A tiny fetch-based HTTP client in the comparison. (summary from the issue)
- [ofetch](https://github.com/unjs/ofetch) — UnJS's fetch wrapper in the comparison. (summary from the issue)
- [Wretch](https://elbywan.github.io/wretch/) — A fluent fetch wrapper in the comparison. (summary from the issue)
- [Node.js Thread Pools on Busy Machines](https://blog.platformatic.dev/more-threads-on-an-already-busy-machine) — Matteo Collina on why sizing pools from CPU count backfires on shared machines. (summary from the issue)
- [Maintaining wait-on at Agent Speed](https://www.kevinold.com/blog/a-week-maintaining-wait-on) — Kevin Old's first week as co-maintainer using an agent-driven workflow. (summary from the issue)
- [wait-on](https://github.com/jeffbski/wait-on) — The package that waits for files, ports or URLs to become available. (summary from the issue)
- [How to Compile JavaScript into a Single Executable](https://flaviocopes.com/javascript-single-executable/) — Flavio Copes compares single-executable builds in Node, Bun and Deno. (summary from the issue)

### Code and tools

- [DOCX 9.9 release](https://github.com/dolanmiu/docx/releases/tag/9.9.0) — Adds Word-like document layout after 9.8's charts, shapes and watermarks. (summary from the issue)
- [DOCX homepage](https://docx.js.org/) — The library's site. (summary from the issue)
- [H3 v2](https://h3.dev/blog/v2) — Pooya Parsa rebuilds the UnJS framework on standard Request and Response so one app runs on Node, Bun, Deno and Workers. (summary from the issue)
- [H3 guide](https://h3.dev/guide) — The H3 documentation. (summary from the issue)
- [Klattsch engine is free software](https://crashunited.itch.io/klattsch/devlog/1580425/klattsch-engine-is-free-software-put-it-in-your-game) — Crash United's npm package for 1980s-style phoneme speech synthesis in Node and browsers, which can even sing. (summary from the issue)
- [Feedsmith 3.0](https://feedsmith.dev/) — Maciej Lamberski's fast RSS, Atom and JSON feed parser and generator. (summary from the issue)
- [Feedsmith quick start](https://feedsmith.dev/quick-start) — Getting started. (summary from the issue)
- [Feedsmith v2 to v3 migration](https://feedsmith.dev/migration/v2-to-v3) — Upgrade guide. (summary from the issue)
- [pnpm 12.10](https://pnpm.io/blog/releases/12.10.0) — An experimental `loaded` linker lets Node load dependencies straight from the pnpm store. (summary from the issue)
- [Hono 5.0 RC migration guide](https://github.com/honojs/hono/blob/v5.0.0-rc.0/docs/MIGRATION.md) — ESM-only, Node 22.12+, and runtime adapters in separate packages. (summary from the issue)
- [Execa 10.1.0 release](https://github.com/sindresorhus/execa/releases/tag/v10.1.0) — Fixes behaviours users may have relied on, such as `extendEnv: false` still inheriting `process.env`. (summary from the issue)
- [Effect 4.0](https://effect.website/blog/releases/effect/40) — A rewritten dependency-free core and consolidated packages. (summary from the issue)
- [Handlebars 4.7.10 release](https://github.com/handlebars-lang/handlebars.js/releases/tag/v4.7.10) — Fixes two critical JavaScript injection flaws in earlier 4.x. (summary from the issue)
- [he 2.0](https://github.com/mathiasbynens/he) — Mathias Bynens' HTML entity encoder/decoder, its first release in 8 years, now ESM with named exports. (summary from the issue)

### Elsewhere in the ecosystem

- [ICANN new gTLD round 2](https://newgtldprogram.icann.org/en/application-rounds/round2) — The new round includes a proposed `.node` domain. (summary from the issue)
- [gtlds.fyi](https://gtlds.fyi/) — A browser for proposed gTLDs. (summary from the issue)
- [Sindre Sorhus disables outside PRs](https://bsky.app/profile/sindresorhus.com/post/3mwtgzhv7uk2t) — He turned off outside pull requests because of AI-generated submissions but will keep maintaining his repos. (summary from the issue)
- [Linking Node.js with mold](https://lemire.me/blog/2026/10/06/linking-node-js-with-mold/) — Daniel Lemire finds mold beats GNU ld and gold for linking Node. (summary from the issue)
- [ts-rust](https://github.com/pingdotgg/ts-rust) — Theo Browne's experimental, mostly AI-built Rust port of the TypeScript 7 compiler. (summary from the issue)
- [2026 Stack Overflow Developer Survey](https://survey.stackoverflow.co/2026) — Results from 30,903 responses. (summary from the issue)

## Packages and tools

- [Platformatic Watt](https://docs.platformatic.dev/docs/getting-started/quick-start) — Node application server running services in worker threads. · area: runtime
- [pm2](https://www.npmjs.com/package/pm2) — Process manager whose cluster mode Booking.com moved away from. · area: devops-infra
- [Node.js](https://nodejs.org/en/blog/release/v26.11.0) — Runtime; 26.11 adds --process-timeout, sqlite virtual tables and Buffer.stringLength(). · area: runtime
- [V8](https://github.com/nodejs/node/pull/66537) — JavaScript engine; 15.5 lands on Node main. · area: runtime
- [vite-plus](https://voidzero.dev/posts/announcing-vite-plus-1-0) — VoidZero's all-in-one toolchain; 1.0 released. · area: build-tooling
- [ffetch](https://github.com/fetch-kit/ffetch) — fetch wrapper with resilience policies. · area: http-networking
- [ky](https://github.com/sindresorhus/ky) — Tiny fetch-based HTTP client. · area: http-networking
- [ofetch](https://github.com/unjs/ofetch) — Better fetch API from UnJS. · area: http-networking
- [wretch](https://elbywan.github.io/wretch/) — Fluent fetch wrapper. · area: http-networking
- [wait-on](https://github.com/jeffbski/wait-on) — Waits for files, ports, sockets or URLs. · area: cli-terminal
- [docx](https://github.com/dolanmiu/docx/releases/tag/9.9.0) — Word document generation; 9.9 adds Word-like layout. · area: utilities
- [h3](https://h3.dev/blog/v2) — UnJS HTTP framework; v2 is built on web standards. · area: web-frameworks
- [Klattsch](https://crashunited.itch.io/klattsch/devlog/1580425/klattsch-engine-is-free-software-put-it-in-your-game) — Retro 1980s vocal synthesis for Node and browsers. · area: utilities
- [feedsmith](https://feedsmith.dev/) — RSS, Atom and JSON feed parser and generator; 3.0 released. · area: utilities
- [pnpm](https://pnpm.io/blog/releases/12.10.0) — Package manager; 12.10 adds an experimental loaded linker. · area: build-tooling
- [hono](https://github.com/honojs/hono/blob/v5.0.0-rc.0/docs/MIGRATION.md) — Web framework; 5.0 RC is ESM-only and needs Node 22.12+. · area: web-frameworks
- [execa](https://github.com/sindresorhus/execa/releases/tag/v10.1.0) — Process execution; 10.1 fixes extendEnv behaviour. · area: cli-terminal
- [effect](https://effect.website/blog/releases/effect/40) — TypeScript effect system; 4.0 rewrites the core. · area: utilities
- [handlebars](https://github.com/handlebars-lang/handlebars.js/releases/tag/v4.7.10) — Templating; 4.7.10 fixes two critical injection flaws. · area: security
- [he](https://github.com/mathiasbynens/he) — HTML entity encoder and decoder; 2.0 moves to ESM. · area: utilities
- [mold](https://lemire.me/blog/2026/10/06/linking-node-js-with-mold/) — Fast linker that beat ld and gold for building Node. · area: build-tooling
- [ts-rust](https://github.com/pingdotgg/ts-rust) — Experimental Rust port of the TypeScript 7 compiler. · area: build-tooling

## Worth learning next

- When worker threads beat a process cluster for SSR workloads, and how to tune GC for them.
- V8 object shapes and dictionary mode, starting with null-prototype objects.

## Source

- Issue on the web: https://nodeweekly.com/issues/643
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11c68be3deaa33)
