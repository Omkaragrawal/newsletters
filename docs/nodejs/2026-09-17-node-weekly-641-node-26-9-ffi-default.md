---
title: "Node Weekly #641: Node 26.9 turns on FFI by default"
source: "Node Weekly"
date: 2026-09-17
topic: nodejs
tags: [node-weekly, nodejs-releases, ffi, worker-threads, rust, http-clients]
link: "https://nodeweekly.com/issues/641"
gmail_thread: "1a0b09b9340b778f"
---

## Summary

Node 26.9 enables the experimental `node:ffi` module by default, adds `node:bench`, a flag-gated Web Workers implementation and worker threads that start up to twice as fast from the built-in snapshot. GitHub explains how it ported Copilot's runtime from Node to Rust piece by piece behind napi-rs shims, `util.debounce()` and `util.throttle()` land on main, and jsdom 30.1 gets big speedups from AI-assisted PRs. The Release WG decides npm 12 will only ship with Node 27.

## Key takeaways

- Node 26.9 turns on `node:ffi` (still experimental), adds `node:bench`, an experimental Web Worker global behind a flag, and faster, leaner worker-thread startup.
- npm 12 will not be bundled into Node 22, 24 or 26; it arrives with Node 27.
- From Node 27 the HTTP client rejects responses with more headers than `request.maxHeadersCount` instead of truncating them.
- Reusing one Undici agent per destination removed most repeated TLS handshakes for a webhook sender.
- GitHub's Copilot Rust port regressions came from number types, `||` semantics and blocking the event loop, which are useful pitfalls for any napi-rs migration.
- Moment.js 2.31.0 fixes a path traversal bug; Express 4.22.3 is a security release; GitHub Actions adds a cache-mode setting against cache poisoning.

## Links

### Featured

- [Why (and How) GitHub Ported Copilot's Runtime from Node to Rust](https://github.blog/ai-and-ml/generative-ai/migrating-the-github-copilot-runtime-to-rust-using-copilot/) — Stephen Toub on moving the runtime to Rust in pieces behind napi-rs shims, and the regressions it hit. (summary from the issue)
- [napi-rs](https://napi.rs/) — The framework for building Node addons in Rust used for the shims. (summary from the issue)

### In brief

- [util.debounce() and util.throttle() (PR #65899)](https://github.com/nodejs/node/pull/65899) — Two utility-library staples land on main for a future release. (summary from the issue)
- [Moment.js 2.31.0 release](https://github.com/moment/moment/releases/tag/2.31.0) — A security release fixing a path traversal bug. (summary from the issue)
- [Moment.js advisory GHSA-4p3w-j4w9-5jqw](https://github.com/moment/moment/security/advisories/GHSA-4p3w-j4w9-5jqw) — The security advisory. (summary from the issue)
- [Node API docs beta](https://beta.docs.nodejs.org/) — The redesign has been merged and should reach nodejs.org/api soon. (summary from the issue)
- [Docs redesign merge comment](https://github.com/nodejs/node/pull/62045#issuecomment-5689768930) — The comment confirming the merge. (summary from the issue)
- [HTTP client header limit (PR #65010)](https://github.com/nodejs/node/pull/65010) — Node 27 rejects responses that exceed `request.maxHeadersCount`. (summary from the issue)

### Release

- [Node.js 26.9.0 (Current) Released](https://nodejs.org/en/blog/release/v26.9.0) — Antoine du Hamel's notes on FFI by default, `node:bench`, experimental Web Workers and faster worker threads. (summary from the issue)
- [node:ffi docs](https://nodejs.org/api/ffi.html#ffi) — Calling native library functions without an addon. (summary from the issue)
- [Worker global docs](https://nodejs.org/api/globals.html#class-worker) — The experimental, flag-gated Web Worker class. (summary from the issue)
- [Faster worker startup (PR #65336)](https://github.com/nodejs/node/pull/65336) — Worker threads start from the built-in snapshot. (summary from the issue)

### Articles

- [Connection Reuse is the Money](https://thelazyweb.dev/connection-reuse-is-the-money) — Mike Murray cuts repeated TLS handshakes in a webhook sender with one Undici agent per destination. (summary from the issue)
- [Undici Agent docs](https://undici.nodejs.org/api/Agent) — Reference for Undici's connection-pooling agent. (summary from the issue)
- [Email, Decoupled from Where and How](https://hackers.pub/@hongminhee/2026/upyo-email-decoupled-from-where-and-how) — Hong Minhee explains the design of the Upyo email library. (summary from the issue)
- [Upyo](https://upyo.org/) — The cross-runtime email library. (summary from the issue)
- [Writing Code That Makes V8 Happy](https://www.audreydoyen.com/blog/en/js-engines-and-v8-en) — Audrey Doyen on writing JavaScript that V8 optimises well. (summary from the issue)
- [Five Software Engineering Roles for Working with AI](https://humanwhocodes.com/blog/2026/09/five-roles-working-ai/) — Nicholas C. Zakas describes five roles engineers take with AI. (summary from the issue)
- [How to Implement a Distributed Circuit Breaker](https://blog.gaborkoos.com/posts/2026-09-14-How-to-Implement-a-Distributed-Circuit-Breaker/) — Gabor Koos builds a circuit breaker shared across instances. (summary from the issue)

### Code and tools

- [Open-sourcing Eraser Diagrams](https://www.eraser.io/blog/open-sourcing-eraser-diagrams) — A Node API and CLI that renders JSON diagrams to PNG or HTML without auto-layout, with routing, icons and styling handled. (summary from the issue)
- [Introducing @platformatic/memcached](https://blog.platformatic.dev/introducing-platformatic-memcached) — Matteo Collina's zero-dependency client using the meta protocol with pipelining, claimed about 3x faster. (summary from the issue)
- [memcached](https://memcached.org/) — The memcached server project. (summary from the issue)
- [jsdom 30.1.0 release](https://github.com/jsdom/jsdom/releases/tag/v30.1.0) — Faster DOM construction, mutations, `getComputedStyle()` and events with less memory, much of it from Codex-assisted PRs. (summary from the issue)
- [XO 5.0.0 release](https://github.com/xojs/xo/releases/tag/v5.0.0) — Now lints `package.json` and enforces import extensions in TypeScript. (summary from the issue)
- [officeParser 8.0](https://github.com/harshankur/officeParser) — Parses Office files and PDFs into an AST with a rewritten PDF extractor. (summary from the issue)
- [oclif 6.0](https://github.com/oclif/oclif) — Salesforce's CLI framework drops legacy plugin installs. (summary from the issue)
- [pg-boss 12.33.0 release](https://github.com/timgit/pg-boss/releases/tag/12.33.0) — Adds a TestClock so tests don't wait on timers. (summary from the issue)
- [Aedes 1.2](https://github.com/moscajs/aedes) — A barebone MQTT broker on any stream server. (summary from the issue)
- [Express 4.22.3 release](https://github.com/expressjs/express/releases/tag/v4.22.3) — A security release for Express 4. (summary from the issue)

### Elsewhere in the ecosystem

- [npmchart.com](https://www.npmchart.com/) — Tracks npm download trends and repo activity. (summary from the issue)
- [npmchart: express](https://www.npmchart.com/p/express) — An example chart. (summary from the issue)
- [Package manager trends](https://nesbitt.io/2026/09/10/package-manager-trends.html) — Andrew Nesbitt reviews sixteen weeks of releases: cooldowns, blocked install scripts and publish-time scans. (summary from the issue)
- [npm 12.0.0 release](https://github.com/npm/cli/releases/tag/v12.0.0) — The npm 12 release cited in the review. (summary from the issue)
- [npm publish-time malware scanning](https://github.blog/changelog/2026-07-28-npm-publish-time-malware-scanning-and-dual-use-metadata/) — The registry's scanning change cited in the review. (summary from the issue)
- [Release WG: npm 12 in Node 27 only](https://github.com/nodejs/Release/issues/1161) — npm 12 is too disruptive for Node 22, 24 or 26. (summary from the issue)
- [GitHub Actions cache mode](https://socket.dev/blog/github-actions-cache-mode) — A setting that limits cache access per workflow or job to defend against cache poisoning. (summary from the issue)
- [TanStack npm compromise postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — The cache-poisoning attack that motivated the setting. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v26.9.0) — Runtime; 26.9 enables node:ffi, adds node:bench, Web Workers and faster worker threads. · area: runtime
- [napi-rs](https://napi.rs/) — Build Node addons in Rust. · area: build-tooling
- [moment](https://github.com/moment/moment/releases/tag/2.31.0) — Date library in maintenance mode; 2.31.0 fixes path traversal. · area: utilities
- [npm](https://github.com/npm/cli/releases/tag/v12.0.0) — Package manager; npm 12 will ship with Node 27. · area: build-tooling
- [undici](https://undici.nodejs.org/api/Agent) — HTTP client whose Agent enables connection reuse. · area: http-networking
- [Upyo](https://upyo.org/) — Cross-runtime email library. · area: messaging-queues
- [Eraser Diagrams](https://www.eraser.io/blog/open-sourcing-eraser-diagrams) — Diagrams as code rendered from JSON. · area: utilities
- [@platformatic/memcached](https://blog.platformatic.dev/introducing-platformatic-memcached) — Fast zero-dependency memcached client. · area: databases-orms
- [jsdom](https://github.com/jsdom/jsdom/releases/tag/v30.1.0) — DOM for Node; 30.1 is much faster. · area: testing
- [xo](https://github.com/xojs/xo/releases/tag/v5.0.0) — ESLint wrapper; 5.0 lints package.json. · area: build-tooling
- [officeParser](https://github.com/harshankur/officeParser) — Office and PDF parser; 8.0 rewrites PDF extraction. · area: utilities
- [oclif](https://github.com/oclif/oclif) — CLI framework; 6.0 drops legacy plugins. · area: cli-terminal
- [pg-boss](https://github.com/timgit/pg-boss/releases/tag/12.33.0) — Postgres job queue; 12.33 adds TestClock. · area: messaging-queues
- [aedes](https://github.com/moscajs/aedes) — MQTT broker; 1.2 released. · area: messaging-queues
- [express](https://github.com/expressjs/express/releases/tag/v4.22.3) — Web framework; 4.22.3 security release. · area: web-frameworks
- [npmchart](https://www.npmchart.com/) — npm download trend tracker. · area: utilities

## Worth learning next

- Undici Agent pooling and keep-alive tuning for services that call many external hosts.
- Incremental Node-to-Rust migration with napi-rs, and the semantic traps GitHub hit.

## Source

- Issue on the web: https://nodeweekly.com/issues/641
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b09b9340b778f)
