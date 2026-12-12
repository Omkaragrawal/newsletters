---
title: "Node Weekly #638: Node 26.8 reads and writes ZIP files"
source: "Node Weekly"
date: 2026-08-27
topic: nodejs
tags: [node-weekly, nodejs-releases, zip, ai-policy, pnpm, postgres]
link: "https://nodeweekly.com/issues/638"
gmail_thread: "1a0440fee772b8de"
---

## Summary

Node 26.8 adds built-in ZIP archive reading and writing plus basic REPL syntax highlighting, and 24.20.0 LTS backports package maps, permission auditing and WebAssembly JSPI. The Node project publishes an official AI use policy for contributors, the annual Node.js user survey opens, and a recap covers the first Node.js Interactive since 2019. pnpm 12 ships as a Rust rewrite with the same commands and lockfile, and Matteo Collina shows query pipelining giving node-postgres 2-3x more throughput.

## Key takeaways

- Node 26.8 can read and write ZIP archives natively (`zlib.ZipBuffer`); 26.8.1 followed hours later to fix a broken version string.
- Node 24.20.0 LTS backports package maps, permission auditing, `node:stream/iter` and WebAssembly JSPI.
- Node's AI policy closes untested AI-written PRs and requires pre-approval for PRs opened by bots.
- pnpm 12 is a stable Rust rewrite that keeps v11's commands and lockfile format.
- Enabling query pipelining in node-postgres is a one-line change reported to give 2-3x throughput.
- AWS Lambda has a public preview Node.js 26 runtime; Electron 44 drops 32-bit builds and needs macOS 13+.

## Links

### Featured

- [A Recap of Node.js Interactive 2026](https://nodejs.org/en/blog/events/nodejs-interactive-2026) — Aviv Keller recaps the first Node.js Interactive since 2019: AI, supply-chain security, WinterCG, QUIC/HTTP/3 and the yearly-major schedule. (summary from the issue)
- [Node.js 26.8.0 (Current) Released](https://nodejs.org/en/blog/release/v26.8.0) — Antoine du Hamel's notes on built-in ZIP reading and writing and REPL syntax highlighting. (summary from the issue)
- [zlib.ZipBuffer docs](https://nodejs.org/api/zlib.html#class-zlibzipbuffer) — API reference for the new ZIP support. (summary from the issue)
- [REPL syntax highlighting PR](https://github.com/nodejs/node/pull/64591) — The PR adding basic highlighting to the REPL. (summary from the issue)
- [Node.js 26.8.1](https://nodejs.org/en/blog/release/v26.8.1) — A same-day fix for a broken version string. (summary from the issue)
- [Node.js 24.20.0 (LTS)](https://nodejs.org/en/blog/release/v24.20.0) — Backports package maps, permission auditing, `node:stream/iter` and WebAssembly JSPI. (summary from the issue)
- [WebAssembly JSPI](https://v8.dev/blog/jspi) — V8's explainer of the JavaScript Promise Integration API. (summary from the issue)

### In brief

- [2026 Node.js user survey](https://linuxfoundation.surveymonkey.com/r/nodejs-users-2026) — The annual survey asking users about future priorities. (summary from the issue)
- [fs.glob in C++ (PR #65392)](https://github.com/nodejs/node/pull/65392) — Aviv Keller's proposed native glob on libuv, benchmarked at over twice the speed; not yet landed. (summary from the issue)
- [Fetch Server API feedback (issue #65314)](https://github.com/nodejs/node/issues/65314) — James Snell asks for input on one handler model for HTTP/1.1, 2 and 3. (summary from the issue)
- [TermDOM](https://termdom.org/) — Build terminal UIs with HTML and CSS in Node, covered in the previous issue. (summary from the issue)
- [TermDOM v0.1.5](https://github.com/bikeshaving/termdom/releases/tag/v0.1.5) — Adds CSS Grid layout. (summary from the issue)
- [Public preview runtimes on AWS Lambda: Node.js 26](https://aws.amazon.com/blogs/compute/introducing-public-preview-runtimes-on-aws-lambda-starting-with-node-js-26-and-python-3-15/) — A preview Node 26 runtime for Lambda. (summary from the issue)
- [Node's Official AI Use Policy and Guidelines](https://github.com/nodejs/node/blob/main/doc/contributing/ai-guidelines.md) — New contributing rules on AI, including closing untested AI PRs and pre-approval for bot PRs. (summary from the issue)

### Articles

- [Query Pipelining in node-postgres: 2-3x Throughput](https://blog.platformatic.dev/query-pipelining-in-node-postgres-2-3x-throughput-with-one-line-of-code) — Matteo Collina shows one config change that raises throughput and lowers latency. (summary from the issue)
- [ESM vs CommonJS: What import and require Actually Do](https://blog.gaborkoos.com/posts/2026-08-14-Your-Modules-Are-Lying-to-You/) — Gabor Koos explains the runtime behaviour of both module systems. (summary from the issue)

### Code and tools

- [pnpm 12](https://pnpm.io/blog/releases/12.0) — Zoltan Kochan announces the stable Rust rewrite with v11's commands and lockfile. (summary from the issue)
- [What's different in pnpm 12](https://pnpm.io/blog/whats-different-in-pnpm-12) — The list of changes from v11. (summary from the issue)
- [Better Auth 1.7](https://better-auth.com/blog/1-7) — Adds a standards-based OAuth server with DPoP, device code flow and MCP auth, with breaking changes. (summary from the issue)
- [GTKX](https://gtkx.dev/) — Eugenio Depalo's library for Linux desktop apps with GTK4 and Adwaita from JSX, no webview. (summary from the issue)
- [Stryker Mutator 10.0](https://stryker-mutator.io/) — Mutation testing that checks whether your tests catch deliberate code changes. (summary from the issue)
- [Stryker supported mutators](https://stryker-mutator.io/docs/mutation-testing-elements/supported-mutators/) — The mutation types Stryker applies. (summary from the issue)
- [StrykerJS getting started](https://stryker-mutator.io/docs/stryker-js/getting-started/) — Setup guide for JavaScript projects. (summary from the issue)
- [SVGO 4.1](https://svgo.dev/) — Node-powered SVG optimiser with stricter XML validation in 4.1. (summary from the issue)
- [SVGO v4.1.0 release](https://github.com/svg/svgo/releases/tag/v4.1.0) — Release notes. (summary from the issue)
- [Electron 44.0.0 release](https://github.com/electron/electron/releases/tag/v44.0.0) — Drops 32-bit builds, needs macOS 13+, aligns the clipboard with the W3C API and adds `net.WebSocket`. (summary from the issue)
- [lz4-napi 2.10.0](https://github.com/antoniomuso/lz4-napi) — Rust-written N-API bindings for LZ4 compression. (summary from the issue)
- [lz4_flex](https://github.com/pseitz/lz4_flex) — The Rust LZ4 implementation underneath. (summary from the issue)
- [grammY 1.46.0](https://github.com/grammyjs/grammY) — Telegram bot framework now supporting Bot API 10.3. (summary from the issue)
- [Telegram Bot API 10.3](https://core.telegram.org/bots/api#august-24-2026) — The Bot API changelog entry. (summary from the issue)
- [Axios 1.20.0](https://github.com/axios/axios) — A new release of the HTTP client. (summary from the issue)
- [node-mongodb-native 7.6.0 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v7.6.0) — Drops MongoDB 4.2 support entirely. (summary from the issue)
- [YouTube.js 18.0.0 release](https://github.com/LuanRT/YouTube.js/releases/tag/v18.0.0) — A JavaScript client for YouTube's internal API. (summary from the issue)
- [node-x11 4.1](https://sidorares.github.io/node-x11/) — Feature-rich X11 protocol client. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 26.8 adds ZIP support and REPL highlighting, 24.20.0 LTS backports package maps. · area: runtime
- [TermDOM](https://termdom.org/) — Terminal UIs with HTML and CSS; 0.1.5 adds CSS Grid. · area: cli-terminal
- [AWS Lambda](https://aws.amazon.com/blogs/compute/introducing-public-preview-runtimes-on-aws-lambda-starting-with-node-js-26-and-python-3-15/) — Serverless platform with a preview Node 26 runtime. · area: devops-infra
- [pg](https://www.npmjs.com/package/pg) — node-postgres client; query pipelining gives 2-3x throughput. · area: databases-orms
- [pnpm](https://pnpm.io/blog/releases/12.0) — Package manager; 12 is a Rust rewrite with the same commands. · area: build-tooling
- [better-auth](https://better-auth.com/blog/1-7) — Auth library; 1.7 adds an OAuth server with DPoP and device flow. · area: security
- [GTKX](https://gtkx.dev/) — Linux desktop apps with GTK4 and React JSX. · area: frontend-ui
- [@stryker-mutator/core](https://stryker-mutator.io/) — Mutation testing framework; 10.0 released. · area: testing
- [svgo](https://svgo.dev/) — SVG optimiser; 4.1 adds stricter XML validation. · area: build-tooling
- [electron](https://github.com/electron/electron) — Desktop app framework; 44 drops 32-bit and adds net.WebSocket. · area: frontend-ui
- [lz4-napi](https://github.com/antoniomuso/lz4-napi) — LZ4 compression bindings; 2.10.0 released. · area: utilities
- [grammy](https://github.com/grammyjs/grammY) — Telegram bot framework; 1.46 supports Bot API 10.3. · area: utilities
- [axios](https://github.com/axios/axios) — HTTP client; 1.20.0 released. · area: http-networking
- [mongodb](https://github.com/mongodb/node-mongodb-native) — MongoDB driver; 7.6 drops MongoDB 4.2. · area: databases-orms
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — YouTube internal API client; 18.0 released. · area: utilities
- [x11](https://sidorares.github.io/node-x11/) — X11 protocol client; 4.1 released. · area: frontend-ui

## Worth learning next

- Pipelining and connection-pool tuning for node-postgres under load.
- Mutation testing with Stryker to measure how strong a test suite really is.

## Source

- Issue on the web: https://nodeweekly.com/issues/638
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0440fee772b8de)
