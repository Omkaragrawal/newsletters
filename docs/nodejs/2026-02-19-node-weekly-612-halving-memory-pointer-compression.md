---
title: "Node Weekly #612: Halving Node.js memory usage with pointer compression"
source: "Node Weekly"
date: 2026-02-19
topic: nodejs
tags: [node-weekly, memory, v8, npm-security, single-executable-apps, benchmarks]
link: "https://nodeweekly.com/issues/612"
gmail_thread: "19c771ad46109b56"
---

## Summary

Matteo Collina looks at `node-caged`, a Docker image that runs Node 25 with V8 pointer compression enabled, claiming about 50% lower memory use, and weighs the tradeoffs. npm 11.10 adds an `--allow-git` flag, bulk trusted-publishing configuration and a `--min-release-age` option, while Temporal edges towards default enablement and single executable apps gain ESM entry points. Tools include Stoolap's embedded SQL database bindings, a fetch network simulator, BrowserPod 1.0, npm-check-updates 19.5 with cooldowns and Tangerine for DNS over HTTPS.

## Key takeaways

- V8 pointer compression can roughly halve Node memory use; `node-caged` packages Node 25 with it enabled, but it limits each isolate's heap size, so check that tradeoff first.
- npm 11.10 adds `--allow-git` (defaulting to `all` now, expected to become `none` in npm 12) and bulk trusted-publishing setup across packages.
- npm also gained `--min-release-age`, and npm-check-updates 19.5 supports cooldowns like `7d`, so new releases can be held back by default.
- Node single executable applications now accept ESM entry points.
- Node 25.6.1 replaces `cjs-module-lexer` with `merv`, and `zlib` is getting custom Brotli dictionaries.
- Tangerine is a drop-in `dns.promises.Resolver` replacement using DNS over HTTPS with retries and server rotation.

## Links

### Top stories

- [Halving Node.js Memory Usage with Pointer Compression](https://blog.platformatic.dev/we-cut-nodejs-memory-in-half) — Matteo Collina covers `node-caged`, a Cloudflare, Igalia and Node project image running Node 25 with pointer compression, and its tradeoffs. (summary from the issue)
- [npm v11.10.0: bulk trusted publishing config and script security](https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/) — GitHub changelog for `--allow-git` and multi-package trusted publishing setup. (summary from the issue)
- [npm CLI PR: --min-release-age](https://github.com/npm/cli/pull/8965) — The pull request adding a minimum release age option to npm. (summary from the issue)

### In brief

- [Node.js 25.6.1 (Current)](https://nodejs.org/en/blog/release/v25.6.1) — Release that swaps `cjs-module-lexer` for `merv`. (summary from the issue)
- [Node.js v24.13.1 (LTS)](https://nodejs.org/en/blog/release/v24.13.1) — LTS release. (summary from the issue)
- [PR: enable Temporal by default](https://github.com/nodejs/node/pull/61806) — Temporal is close to being on by default in Node. (summary from the issue)
- [PR: SEA ESM entrypoints](https://github.com/nodejs/node/pull/61813) — Joyee Cheung adds ESM entry point support to single executable applications. (summary from the issue)
- [Single executable applications docs](https://nodejs.org/api/single-executable-applications.html) — Node's documentation for building SEAs. (summary from the issue)
- [PR: node:vfs](https://github.com/nodejs/node/pull/61478) — Collina's virtual file system work, which may let SEAs access bundled non-builtin modules. (summary from the issue)
- [Socket analysis one click away on npm](https://socket.dev/blog/socket-security-analysis-is-now-one-click-away-on-npm) — npm package pages now link to Socket's security analysis. (summary from the issue)
- [Socket analysis for express](https://socket.dev/npm/package/express) — Example of a Socket package report. (summary from the issue)
- [PR: custom Brotli dictionaries](https://github.com/nodejs/node/pull/61763) — `zlib` support for custom Brotli compression dictionaries. (summary from the issue)

### Benchmarks

- [Node.js vs Deno vs Bun Performance Benchmarks](https://www.repoflow.io/blog/node-js-vs-deno-vs-bun-performance-benchmarks) — RepoFlow's micro-benchmarks of the three runtimes, best read critically. (summary from the issue)
- [Node.js 16 to 25 benchmarks](https://www.repoflow.io/blog/node-js-16-to-25-benchmarks-how-performance-evolved-over-time) — RepoFlow's earlier comparison of performance across Node versions. (summary from the issue)

### Code and tools

- [Introducing @stoolap/node](https://stoolap.io/blog/2026/02/19/introducing-stoolap-node/) — NAPI-RS bindings for Stoolap, a pure-Rust embedded SQL database whose lock-free MVCC means readers never block writers. (summary from the issue)
- [Stoolap](https://stoolap.io/) — Project site for the embedded database. (summary from the issue)
- [Stoolap playground](https://stoolap.io/playground/) — Browser playground running Stoolap via WebAssembly. (summary from the issue)
- [fetch-network-simulator](https://github.com/thisiskps/fetch-network-simulator) — Intercepts `fetch` to drop, delay or throttle requests and simulate poor networks. (summary from the issue)
- [BrowserPod 1.0](https://labs.leaningtech.com/blog/browserpod-10) — WASM-based in-browser sandboxes launching with Node, aimed at agentic coding, web IDEs and interactive docs. (summary from the issue)
- [CheerpX](https://cheerpx.io/) — The x86 virtualisation tech from the team behind BrowserPod. (summary from the issue)
- [npm-check-updates 19.5](https://github.com/raineorshine/npm-check-updates) — Adds an interactive `-i` mode and cooldown filters such as `7d` or `12h`. (summary from the issue)
- [Tangerine](https://github.com/forwardemail/tangerine) — DNS over HTTPS replacement for `dns.promises.Resolver` with retries, timeouts and server rotation. (summary from the issue)
- [pnpm v10.30.0](https://github.com/pnpm/pnpm) — `pnpm why` now shows a reverse dependency tree. (summary from the issue)
- [pnpm why docs](https://pnpm.io/cli/why) — Documentation for the command. (summary from the issue)
- [jsdom 28.1](https://github.com/jsdom/jsdom/releases/tag/28.1.0) — Pure JS web standards implementation for tests and scraping. (summary from the issue)
- [google-spreadsheet 5.2](https://github.com/theoephraim/node-google-spreadsheet) — Wrapper for the Google Sheets API. (summary from the issue)
- [Mineflayer 4.35](https://prismarinejs.github.io/mineflayer/) — Library for writing Minecraft bots in JavaScript. (summary from the issue)
- [qs 6.15.0](https://github.com/ljharb/qs) — Query string parsing and stringifying. (summary from the issue)
- [typescript-eslint 8.56.0](https://github.com/typescript-eslint/typescript-eslint/releases/tag/v8.56.0) — Adds ESLint 10 support. (summary from the issue)

### Elsewhere in the ecosystem

- [Introducing Geist Pixel](https://vercel.com/blog/introducing-geist-pixel) — A bitmap-style addition to Vercel's Geist font family. (summary from the issue)
- [Electrobun v1](https://blackboard.sh/blog/electrobun-v1/) — Desktop app framework on the system webview, Bun and Zig, with bundles as small as 12MB. (summary from the issue)
- [Electrobun docs](https://blackboard.sh/electrobun/docs/) — Documentation for Electrobun. (summary from the issue)
- [three-quake](https://mrdoob.github.io/three-quake/) — Mr.doob's browser port of Quake. (summary from the issue)
- [three-descent](https://mrdoob.github.io/three-descent/) — A Descent port for the browser by the same author. (summary from the issue)
- [Deno 2.6.10](https://github.com/denoland/deno/releases/tag/v2.6.10) — Adds `deno install --compile` to install scripts as compiled executables. (summary from the issue)

## Packages and tools

- [node-caged](https://blog.platformatic.dev/we-cut-nodejs-memory-in-half) — Docker image of Node 25 with V8 pointer compression. · area: runtime
- [npm](https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/) — Package manager; 11.10 adds `--allow-git`, bulk trusted publishing and `--min-release-age`. · area: build-tooling
- [Node.js](https://nodejs.org/en/blog/release/v25.6.1) — Runtime; 25.6.1 uses `merv` and SEAs gain ESM entry points. · area: runtime
- [cjs-module-lexer](https://www.npmjs.com/package/cjs-module-lexer) — CommonJS export detector replaced by `merv` in Node. · area: runtime
- [Socket](https://socket.dev/blog/socket-security-analysis-is-now-one-click-away-on-npm) — Supply-chain analysis now linked from npm pages. · area: security
- [@stoolap/node](https://stoolap.io/blog/2026/02/19/introducing-stoolap-node/) — Node bindings for the Rust embedded SQL database Stoolap. · area: databases-orms
- [fetch-network-simulator](https://github.com/thisiskps/fetch-network-simulator) — Simulates bad networks for `fetch`. · area: testing
- [BrowserPod](https://labs.leaningtech.com/blog/browserpod-10) — WASM in-browser code sandboxes; 1.0 launched. · area: devops-infra
- [npm-check-updates](https://github.com/raineorshine/npm-check-updates) — Dependency upgrader; 19.5 adds interactive mode and cooldowns. · area: build-tooling
- [tangerine](https://github.com/forwardemail/tangerine) — DNS over HTTPS resolver. · area: http-networking
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.30 adds a reverse tree to `pnpm why`. · area: build-tooling
- [jsdom](https://github.com/jsdom/jsdom/releases/tag/28.1.0) — DOM implementation; 28.1 released. · area: testing
- [google-spreadsheet](https://github.com/theoephraim/node-google-spreadsheet) — Google Sheets API wrapper; 5.2 released. · area: utilities
- [mineflayer](https://prismarinejs.github.io/mineflayer/) — Minecraft bot library; 4.35 released. · area: utilities
- [qs](https://github.com/ljharb/qs) — Query string library; 6.15.0 released. · area: http-networking
- [typescript-eslint](https://github.com/typescript-eslint/typescript-eslint/releases/tag/v8.56.0) — TypeScript linting; 8.56.0 supports ESLint 10. · area: build-tooling
- [Electrobun](https://blackboard.sh/blog/electrobun-v1/) — Bun-based desktop app framework; v1 released. · area: frontend-ui
- [Deno](https://github.com/denoland/deno/releases/tag/v2.6.10) — Runtime; 2.6.10 adds `deno install --compile`. · area: runtime

## Worth learning next

- V8 heap layout and pointer compression, and how heap limits interact with container memory limits.
- Setting a minimum release age for npm installs in CI.
- Single executable applications for distributing Node CLIs and agents.

## Source

- Issue on the web: https://nodeweekly.com/issues/612
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c771ad46109b56)
