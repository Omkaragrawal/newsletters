---
title: "Node Weekly #630: Node.js 26.4 lands package maps"
source: "Node Weekly"
date: 2026-06-25
topic: nodejs
tags: [node-weekly, nodejs-releases, package-maps, npm, typescript, websockets]
link: "https://nodeweekly.com/issues/630"
gmail_thread: "19eff134b2ae765a"
---

## Summary

Node 26.4 adds experimental package maps, letting Node resolve packages from a static JSON file rather than walking `node_modules`, and the first pieces of the node:vfs subsystem appear. NodeSource argues that npm 12's default-off install scripts remove only one attack trigger, the first npm 12 preview ships, Deno previews desktop apps and Vercel launches Eve for building agents. TypeScript 7.0 reaches release candidate with roughly 10x faster builds.

## Key takeaways

- Package maps (experimental in Node 26.4) resolve dependencies from a static JSON map instead of searching `node_modules`.
- Blocking install scripts doesn't stop compromised code that runs on import; Node's permission model and sandboxing are the real limits.
- TypeScript 7.0 RC (the Go compiler) drops `moduleResolution: node`/`node10` and requires needed `@types` packages to be listed explicitly.
- Vercel Functions support WebSockets in public beta, so code using `ws` works unchanged; a benchmark of five Node WebSocket servers found a misleading 20x latency gap traced to tooling.
- GitHub's `actions/checkout` v7 refuses common "pwn request" patterns such as checking out fork PR code in `pull_request_target`.
- cookie 2.0 is faster and ESM-only; AccessControl 3.0 adds a policy engine with conditions and audit hooks.

## Links

### Featured

- [Node.js 26.4.0 release](https://nodejs.org/en/blog/release/v26.4.0) — Antoine du Hamel's notes: experimental package maps and the first parts of Matteo Collina's node:vfs subsystem. (summary from the issue)
- [Package maps docs](https://nodejs.org/api/packages.html#package-maps) — How Node resolves packages from a static JSON map. (summary from the issue)
- [node:vfs pull request](https://github.com/nodejs/node/pull/63115) — The PR adding a virtual file system subsystem. (summary from the issue)
- [Node.js 24.18.0 (LTS)](https://nodejs.org/en/blog/release/v24.18.0) — An LTS release out the same week. (summary from the issue)
- [Node.js 22.23.1 (LTS)](https://nodejs.org/en/blog/release/v22.23.1) — The older LTS line's release that week. (summary from the issue)
- [Blocking Install Scripts is Not a Silver Bullet](https://nodesource.com/blog/npm-v12-install-scripts-not-a-silver-bullet) — Ulises Gascon argues compromised code still runs on import, so the permission model and sandboxing matter more than npm 12's default. (summary from the issue)
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — The npm v12 changelog the article responds to. (summary from the issue)
- [Node permissions model](https://nodejs.org/api/permissions.html) — Docs for restricting what Node code can access. (summary from the issue)

### In brief

- [npm 12.0.0-pre.1](https://github.com/npm/cli/releases/tag/v12.0.0-pre.1) — The first preview of npm 12 for testing. (summary from the issue)
- [Deno](https://deno.com/) — Deno has begun showing a feature for building Electron-style cross-platform desktop apps. (summary from the issue)
- [Deno desktop docs](https://docs.deno.com/runtime/desktop/) — Docs for desktop apps with cross-compilation and a choice of bundled Chromium or system WebView. (summary from the issue)
- [WebSocket support in Vercel Functions (public beta)](https://vercel.com/changelog/websocket-support-is-now-in-public-beta) — Node code using `ws` now works in Vercel Functions without extra setup. (summary from the issue)
- [pnpr](https://pnpm.io/pnpr/) — An experimental pnpm-compatible npm registry server written in Rust. (summary from the issue)

### Articles

- [What If npm Ran on AT Protocol?](https://www.jasnell.me/posts/what-if-npm-ran-on-atproto) — James Snell sketches a package system built on the protocol behind Bluesky. (summary from the issue)
- [Benchmarking 5 WebSocket Servers for Node.js](https://evilmartians.com/chronicles/choose-your-fighter-benchmarking-5-websocket-servers-for-nodejs) — Irina Nazarova's routine benchmark turns into an investigation of a banned IP, a misleading load generator and a 20x latency gap. (summary from the issue)
- [JavaScript Still Can't Ship a Full-Stack Module](https://wasp.sh/blog/2026/06/22/javascript-still-cant-ship-a-full-stack-module) — Mihovil Ilakovac asks why JavaScript lacks modules that bundle frontend and backend code like Rails or Laravel. (summary from the issue)
- [The Performance of WebAssembly Runtimes in 2026](https://00f.net/2026/06/23/webassembly-runtimes-2026/) — Frank Denis compares WebAssembly runtimes, including Node/V8. (summary from the issue)

### Code and tools

- [Introducing Eve](https://vercel.com/blog/introducing-eve) — Vercel's Next.js-style framework for agents written in TypeScript and Markdown, usable off Vercel with some config. (summary from the issue)
- [Eve homepage](https://vercel.com/eve) — The project page for Eve. (summary from the issue)
- [Announcing TypeScript 7.0 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-rc/) — Daniel Rosenwasser on the Go-based compiler's RC, with about 10x faster builds and removed legacy module resolution. (summary from the issue)
- [AccessControl 3.0](https://onury.io/accesscontrol/) — Onur Yıldırım's RBAC/ABAC library gains a policy engine with grant conditions, ownership, restriction gates and audit hooks. (summary from the issue)
- [AccessControl: what's new](https://onury.io/accesscontrol/whats-new/) — The v3 change list. (summary from the issue)
- [Camaro 6.5](https://github.com/tuananh/camaro) — A fast XML-to-JSON converter built on pugixml bindings. (summary from the issue)
- [Tedious 20.0](https://github.com/tediousjs/tedious) — A TDS implementation for connecting to SQL Server. (summary from the issue)
- [node-mssql 12.6](https://github.com/tediousjs/node-mssql) — SQL Server client that uses Tedious or msnodesqlv8. (summary from the issue)
- [msnodesqlv8](https://github.com/TimelordUK/node-sqlserver-v8) — Native SQL Server driver usable by node-mssql. (summary from the issue)
- [Chardet 2.2](https://github.com/runk/node-chardet) — Statistical character encoding detection for about 30 encodings. (summary from the issue)
- [cookie 2.0.0 release](https://github.com/jshttp/cookie/releases/tag/v2.0.0) — The HTTP cookie parser and serialiser is faster and ESM-only. (summary from the issue)

### Elsewhere in the ecosystem

- [Cloudflare temporary accounts](https://blog.cloudflare.com/temporary-accounts/) — Create and deploy Workers on 60-minute temporary accounts, pitched at AI agents. (summary from the issue)
- [Workers Node.js compatibility](https://developers.cloudflare.com/workers/runtime-apis/nodejs/) — Which Node APIs Cloudflare Workers support. (summary from the issue)
- [Shared-memory threads for JavaScriptCore](https://github.com/oven-sh/WebKit/pull/249) — Bun's proposal for traditional shared-memory threads, unlike Node's worker threads. (summary from the issue)
- [Node worker threads docs](https://nodejs.org/api/worker_threads.html#worker-threads) — Node's existing threading model for comparison. (summary from the issue)
- [Safer pull_request_target defaults for actions/checkout](https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout/) — checkout v7 refuses fetching fork PR code in `pull_request_target` and `workflow_run` workflows. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 26.4 adds experimental package maps and early node:vfs. · area: runtime
- [npm](https://github.com/npm/cli) — Package manager; first npm 12 preview released. · area: build-tooling
- [Deno](https://deno.com/) — Runtime previewing desktop app support. · area: runtime
- [ws](https://www.npmjs.com/package/ws) — WebSocket library now usable in Vercel Functions. · area: http-networking
- [Vercel Functions](https://vercel.com/changelog/websocket-support-is-now-in-public-beta) — Serverless functions with WebSocket support in beta. · area: devops-infra
- [pnpr](https://pnpm.io/pnpr/) — Experimental Rust npm registry server from pnpm. · area: build-tooling
- [Eve](https://vercel.com/eve) — Vercel's Next.js-style agent framework. · area: ai-llm
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript; 7.0 RC is the Go compiler with about 10x faster builds. · area: build-tooling
- [accesscontrol](https://github.com/onury/accesscontrol) — RBAC and ABAC library; 3.0 adds a policy engine. · area: security
- [camaro](https://github.com/tuananh/camaro) — XML to JSON converter; 6.5 released. · area: utilities
- [tedious](https://github.com/tediousjs/tedious) — SQL Server TDS driver; 20.0 released. · area: databases-orms
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 12.6 released. · area: databases-orms
- [msnodesqlv8](https://github.com/TimelordUK/node-sqlserver-v8) — Native SQL Server driver. · area: databases-orms
- [chardet](https://github.com/runk/node-chardet) — Character encoding detection; 2.2 released. · area: utilities
- [cookie](https://github.com/jshttp/cookie) — HTTP cookie parser; 2.0 is faster and ESM-only. · area: http-networking
- [actions/checkout](https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout/) — GitHub Action; v7 blocks common pwn-request patterns. · area: devops-infra

## Worth learning next

- How package maps compare with import maps and what they could do for cold-start time.
- Node's permission model as a defence against compromised dependencies at runtime.
- Migrating a project to TypeScript 7's stricter module resolution.

## Source

- Issue on the web: https://nodeweekly.com/issues/630
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eff134b2ae765a)
