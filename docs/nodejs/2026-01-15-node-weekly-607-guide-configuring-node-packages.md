---
title: "Node Weekly #607: A new guide to configuring Node packages"
source: "Node Weekly"
date: 2026-01-15
topic: nodejs
tags: [node-weekly, security-releases, asynclocalstorage, esm, job-queues, sqlite]
link: "https://nodeweekly.com/issues/607"
gmail_thread: "19bc248e88f51378"
---

## Summary

The delayed December security releases finally shipped as Node 25.3.0, 24.13.0, 22.22.0 and 20.20.0, and Matteo Collina and Joyee Cheung explain one of the five fixes: a recursion bug that could crash apps using `async_hooks` or AsyncLocalStorage with no catchable error. The Node team also published a work-in-progress official guide to configuring packages and migrating them to ESM. Other items cover iterator helpers, Aspire 13 treating JavaScript as first-class, choosing a job queue (BullMQ usually), better-sqlite3 12.6, memlab 2.0 and pnpm 10.28.

## Key takeaways

- Upgrade to Node 25.3.0, 24.13.0, 22.22.0 or 20.20.0; the January 13 releases fix five vulnerabilities after slipping from December.
- Deep recursion could make apps that use `async_hooks` or AsyncLocalStorage (APMs, request context) exit with no catchable error; libraries and frameworks also needed fixes.
- The official Node package examples guide covers `exports`, dual packages and migrating existing packages to ESM.
- Iterator helpers let you process data lazily instead of materialising arrays at every step.
- For Node job queues, the comparison's conclusion is that BullMQ is the right choice most of the time.
- With node-sqlite3 unmaintained, better-sqlite3 (12.6, SQLite 3.51.2) is the recommended SQLite library.
- pnpm 10.28 adds a `beforePacking` hook to rewrite `package.json` at publish time without touching the local file.

## Links

### Top stories

- [The Node.js January 13, 2026 Security Releases](https://nodejs.org/en/blog/vulnerability/december-2025-security-releases) — Security releases for 25.x, 24.x, 22.x and 20.x that slipped from December because of their complexity. (summary from the issue)
- [Mitigating a DoS Vulnerability Related to async_hooks](https://nodejs.org/en/blog/vulnerability/january-2026-dos-mitigation-async-hooks) — Collina and Cheung explain how recursion could crash apps using `async_hooks` or AsyncLocalStorage without a catchable error. (summary from the issue)
- [Node.js fixes AsyncLocalStorage crash bug](https://socket.dev/blog/node-js-fixes-asynclocalstorage-crash-bug-that-could-take-down-production-servers) — Socket's higher-level summary of the same bug. (summary from the issue)
- [The Official Node.js Package Configuration Guide](https://nodejs.github.io/package-examples/) — An in-progress guide from the Node team on creating and configuring packages, including ESM migration. (summary from the issue)

### In brief

- [Node Congress](https://nodecongress.com/) — Online JavaScript event on March 26-27. (summary from the issue)
- [Vercel Sandbox defaults to Node.js 24](https://vercel.com/changelog/node-js-runtime-now-defaults-to-version-24-for-vercel-sandbox) — Vercel Sandbox's default runtime is now Node 24. (summary from the issue)

### Articles

- [Stop Turning Everything Into Arrays](https://allthingssmitty.com/2026/01/12/stop-turning-everything-into-arrays-and-do-less-work-instead/) — Matt Smith shows how iterator helpers process data lazily and avoid needless work. (summary from the issue)
- [Node.js Becomes a First-Class Citizen in Microsoft Aspire](https://devblogs.microsoft.com/aspire/aspire-for-javascript-developers/) — Aspire 13 runs Vite, Node and full-stack JS apps with service discovery, telemetry and production containers. (summary from the issue)
- [Choosing the Right Node.js Job Queue](https://judoscale.com/blog/node-task-queues) — Jeff Morhous compares job queue options and lands on BullMQ for most cases. (summary from the issue)
- [JavaScript's for-of Loops Are Actually Fast](https://waspdev.com/articles/2026-01-01/javascript-for-of-loops-are-actually-fast) — Suren Enfiajyan argues `for...of` performs well. (summary from the issue)
- [How to Learn to Build Apps in 2026](https://medium.com/effortless-programming/how-to-learn-to-build-apps-in-2025-2293d340886b) — Eric Elliott's advice on learning app development. (summary from the issue)

### Code and tools

- [better-sqlite3 12.6](https://github.com/WiseLibs/better-sqlite3) — Fast, simple SQLite library, recommended now node-sqlite3 is unmaintained. (summary from the issue)
- [better-sqlite3 v12.6.0 release](https://github.com/WiseLibs/better-sqlite3/releases/tag/v12.6.0) — Upgrades to SQLite 3.51.2. (summary from the issue)
- [better-sqlite3 API docs](https://github.com/WiseLibs/better-sqlite3/blob/master/docs/api.md) — Library API reference. (summary from the issue)
- [tinypdf](https://github.com/Lulzx/tinypdf) — Dependency-free PDF library under 400 lines for basic shapes and text. (summary from the issue)
- [Ohm](https://ohmjs.org/) — Toolkit for building PEG-based parsers for interpreters, compilers and analysis tools. (summary from the issue)
- [Ohm editor](https://ohmjs.org/editor/) — Online grammar editor. (summary from the issue)
- [memlab 2.0](https://facebook.github.io/memlab/) — Meta's framework for finding JavaScript memory leaks by comparing heap snapshots from scripted scenarios. (summary from the issue)
- [pnpm 10.28](https://pnpm.io/blog/releases/10.28) — Adds a `beforePacking` hook to customise `package.json` at publish time. (summary from the issue)
- [actions/setup-node 6.2](https://github.com/actions/setup-node/releases/tag/v6.2.0) — GitHub Action to install a specific Node version. (summary from the issue)
- [LogTape 2.0](https://github.com/dahlia/logtape) — Simple logging library for all major JavaScript runtimes. (summary from the issue)
- [LogTape 2.0 changelog](https://github.com/dahlia/logtape/blob/main/CHANGES.md#version-200) — Changes in version 2.0. (summary from the issue)
- [OpenAI Node 6.16](https://github.com/openai/openai-node) — Official Node library for OpenAI's APIs. (summary from the issue)
- [exiftool-vendored.js v35](https://github.com/photostructure/exiftool-vendored.js) — Reads and writes photo metadata via ExifTool. (summary from the issue)
- [NodeBB 4.8](https://github.com/NodeBB/NodeBB/releases/tag/v4.8.0) — Release of the Node-based forum software. (summary from the issue)

### Elsewhere in the ecosystem

- [Doom running in TypeScript types](https://socket.dev/blog/typescript-types-running-doom) — Dimitri Mitropoulos got Doom running inside TypeScript's type system. (summary from the issue)
- [How Doom in TypeScript types works](https://www.youtube.com/watch?v=9gqj7q1aEFs) — A six-hour walkthrough with Dillon Mulroy. (summary from the issue)
- [The Concise TypeScript Book](https://github.com/gibbok/typescript-book) — A short, free and open TypeScript guide. (summary from the issue)
- [Deno vs Oracle trademark update](https://bsky.app/profile/deno.land/post/3mbuirnjqxc22) — A 60-day extension pushes the JavaScript trademark case into 2027. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/vulnerability/december-2025-security-releases) — Runtime; 25.3.0, 24.13.0, 22.22.0 and 20.20.0 fix five vulnerabilities. · area: runtime
- [Vercel Sandbox](https://vercel.com/changelog/node-js-runtime-now-defaults-to-version-24-for-vercel-sandbox) — Isolated compute that now defaults to Node 24. · area: devops-infra
- [Aspire](https://devblogs.microsoft.com/aspire/aspire-for-javascript-developers/) — Microsoft's app orchestration stack; 13 supports JavaScript apps first-class. · area: devops-infra
- [bullmq](https://www.npmjs.com/package/bullmq) — Redis-based job queue recommended for most Node use. · area: messaging-queues
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3/releases/tag/v12.6.0) — SQLite library; 12.6 uses SQLite 3.51.2. · area: databases-orms
- [sqlite3](https://www.npmjs.com/package/sqlite3) — node-sqlite3, now unmaintained. · area: databases-orms
- [tinypdf](https://github.com/Lulzx/tinypdf) — Minimal PDF creation. · area: utilities
- [ohm-js](https://ohmjs.org/) — PEG parser toolkit. · area: utilities
- [memlab](https://facebook.github.io/memlab/) — Memory leak detection; 2.0 released. · area: observability
- [pnpm](https://pnpm.io/blog/releases/10.28) — Package manager; 10.28 adds `beforePacking`. · area: build-tooling
- [actions/setup-node](https://github.com/actions/setup-node/releases/tag/v6.2.0) — GitHub Action for Node; 6.2 released. · area: devops-infra
- [@logtape/logtape](https://github.com/dahlia/logtape) — Cross-runtime logging; 2.0 released. · area: observability
- [openai](https://github.com/openai/openai-node) — OpenAI Node SDK; 6.16 released. · area: ai-llm
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — Photo metadata via ExifTool; v35 released. · area: utilities
- [NodeBB](https://github.com/NodeBB/NodeBB/releases/tag/v4.8.0) — Forum software; 4.8 released. · area: web-frameworks

## Worth learning next

- How AsyncLocalStorage is used for request context and tracing, and its failure modes.
- BullMQ in depth: retries, backoff, concurrency and idempotent jobs.
- Package `exports` maps and publishing dual CJS/ESM internal packages.

## Source

- Issue on the web: https://nodeweekly.com/issues/607
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc248e88f51378)
