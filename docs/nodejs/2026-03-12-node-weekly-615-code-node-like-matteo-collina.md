---
title: "Node Weekly #615: Can we all code Node like Matteo Collina?"
source: "Node Weekly"
date: 2026-03-12
topic: nodejs
tags: [node-weekly, ai-assisted-development, temporal-api, blocking-io, orms, sqlite]
link: "https://nodeweekly.com/issues/615"
gmail_thread: "19ce36451cb89ae8"
---

## Summary

Matteo Collina has published his personal AI agent skills for Node, Fastify and documentation work, and Simon Maple benchmarks how such skills behave across Claude models. Node's one-major-per-year release schedule is now official, Temporal reached TC39 stage 4 and is tracked for default enablement in Node 26, and TypeScript 6.0 hit RC. Other highlights: a scan finding blocking I/O in 76% of 250 Node repos, built-in Zstd dictionary compression, MikroORM 7 dropping Knex for Kysely, and node-sqlite3 becoming unmaintained.

## Key takeaways

- Node will ship one major release per year starting with Node 27; LTS users are largely unaffected.
- Temporal reached TC39 stage 4, and Node is tracking enabling it by default, most likely in Node 26.
- 76% of 250 scanned Node repos used blocking I/O such as `execSync`, `existsSync` or `readFileSync`; the post benchmarks the cost on the event loop.
- Node 24.6+ and 22.19+ include Zstd dictionary compression in `zlib`, which can shrink small, similar payloads dramatically.
- node-sqlite3 6.0 is its last release; move to better-sqlite3 or the built-in `node:sqlite`.
- MikroORM 7 replaces Knex with Kysely, drops all core dependencies, adds a type-safe query builder with CTEs and is native ESM.
- An LLM-driven issue triage bot that read issue titles was the entry point for stealing npm tokens and compromising the Cline CLI: never feed untrusted text into a privileged agent.

## Links

### Featured

- [Matteo Collina's Personal Skills for AI-Assisted Node Development](https://adventures.nodeland.dev/archive/my-personal-skills-for-ai-assisted-nodejs/) — Collina's condensed set of agent skills capturing his Node, Fastify and documentation practices. (summary from the issue)
- [Node skill](https://github.com/mcollina/skills/blob/main/skills/node/SKILL.md) — The Node.js skill file. (summary from the issue)
- [Fastify skill](https://github.com/mcollina/skills/blob/main/skills/fastify/SKILL.md) — The Fastify skill file. (summary from the issue)
- [Documentation skill](https://github.com/mcollina/skills/blob/main/skills/documentation/SKILL.md) — The documentation-writing skill file. (summary from the issue)
- [Benchmarking AI skills across Claude models](https://tessl.io/blog/your-skill-works-on-opus-does-it-make-haiku-worse-benchmarking-ai-skills-across-claude-models/) — Simon Maple tests whether skills that help one Claude model can hurt a smaller one. (summary from the issue)

### In brief

- [Evolving the Node.js release schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule) — The official move to one major per year from Node 27. (summary from the issue)
- [TypeScript 6.0 Release Candidate](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0-rc/) — RC with only minor changes since the beta. (summary from the issue)
- [What's new since the beta](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0-rc/#what%E2%80%99s-new-since-the-beta) — The short list of RC changes. (summary from the issue)
- [TC39 March 2026 agenda](https://github.com/tc39/agendas/blob/main/2026/03.md) — The meeting agenda where Temporal advanced to stage 4. (summary from the issue)
- [Temporal: The 9-Year Journey to Fix Time in JavaScript](https://bloomberg.github.io/js-blog/post/temporal/) — Jason Williams on what is wrong with `Date` and what Temporal provides. (summary from the issue)
- [Node issue: enable Temporal by default](https://github.com/nodejs/node/issues/57127) — Tracking issue for turning Temporal on by default, likely in Node 26. (summary from the issue)
- [Node.js v25.8.1 (Current)](https://nodejs.org/en/blog/release/v25.8.1) — Current-line release. (summary from the issue)
- [Node.js v22.22.1 (LTS)](https://nodejs.org/en/blog/release/v22.22.1) — LTS release. (summary from the issue)
- [Node.js v20.20.1 (LTS)](https://nodejs.org/en/blog/release/v20.20.1) — LTS release. (summary from the issue)

### Articles

- [In a Scan of 250 Node Repos for Blocking I/O, 76% Had It](https://stackinsight.dev/blog/blocking-io-empirical-study/) — An empirical study of blocking I/O in real projects, with benchmarks of `execSync`, `existsSync` and `readFileSync`. (summary from the issue)
- [Dictionary Compression is Finally Here, And It's Ridiculously Good](https://httptoolkit.com/blog/dictionary-compression-performance-zstd-brotli/) — Tim Perry shows the gains from Zstd and Brotli dictionary compression, with Zstd dictionaries built into recent Node `zlib`. (summary from the issue)
- [Source Maps: Shipping Features Through Standards](https://bloomberg.github.io/js-blog/post/standardizing-source-maps/) — Jon Kuperman on how source map features are standardised. (summary from the issue)
- [AdonisJS 7 Transformers: A Deep Dive](https://mezielabs.com/articles/adonisjs-7-transformers-a-deep-dive) — A detailed look at the transformers feature in AdonisJS 7. (summary from the issue)

### Code and tools

- [ArkType 2.2](https://arktype.io/docs/blog/2.2) — Adds `type.fn` for functions whose arguments and return values are validated at runtime. (summary from the issue)
- [MikroORM 7](https://mikro-orm.io/blog/mikro-orm-7-released) — Swaps Knex for Kysely, drops core dependencies, adds a type-safe query builder with CTEs and ships as native ESM. (summary from the issue)
- [MikroORM v6 to v7 upgrade guide](https://mikro-orm.io/docs/upgrading-v6-to-v7) — Migration steps for the new major. (summary from the issue)
- [node-sqlite3 6.0](https://github.com/TryGhost/node-sqlite3) — The popular SQLite binding's final release before becoming unmaintained. (summary from the issue)
- [better-sqlite3 12.7](https://github.com/WiseLibs/better-sqlite3/releases/tag/v12.7.0) — The suggested replacement, now at 12.7. (summary from the issue)
- [node:sqlite docs](https://nodejs.org/api/sqlite.html) — Node's built-in SQLite module, the other suggested alternative. (summary from the issue)
- [Systeminformation](https://github.com/sebhildebrandt/systeminformation) — Queries hardware and OS details (CPU, USB, Bluetooth, Wi-Fi and more), now supporting the latest Macs. (summary from the issue)
- [Emittery 2.0](https://github.com/sindresorhus/emittery/releases/tag/v2.0.0) — Small modern async event emitter for Node and browsers. (summary from the issue)
- [Verdaccio 6.3](https://github.com/verdaccio/verdaccio#readme) — Private npm registry with proxying and caching; v7 is in beta. (summary from the issue)
- [get-windows 9.3](https://github.com/sindresorhus/get-windows) — Metadata about active and open windows across macOS, Windows and Linux. (summary from the issue)
- [Poku 4.0](https://poku.io/) — Test runner that runs one suite across Node, Bun and Deno. (summary from the issue)
- [Mercurius 16.8](https://github.com/mercurius-js/mercurius) — GraphQL servers and gateways on Fastify. (summary from the issue)
- [SQLite JS 1.3](https://github.com/sqliteai/sqlite-js) — Write custom SQLite functions in JavaScript. (summary from the issue)
- [wallpaper 7.3](https://github.com/sindresorhus/wallpaper) — Set the desktop wallpaper from code. (summary from the issue)
- [fnm 1.39.0](https://github.com/Schniz/fnm) — Fast Node version manager written in Rust. (summary from the issue)
- [ESLint v10.0.3](https://eslint.org/blog/2026/03/eslint-v10.0.3-released/) — Patch release. (summary from the issue)
- [ESLint v9.39.4](https://eslint.org/blog/2026/03/eslint-v9.39.4-released/) — Patch release for the 9.x line. (summary from the issue)
- [pnpm v10.32.0](https://pnpm.io/blog/releases/10.32) — Release notes for pnpm 10.32. (summary from the issue)
- [Prisma 7.5](https://github.com/prisma/prisma/releases/tag/7.5.0) — Release notes for the ORM. (summary from the issue)

### Elsewhere in the ecosystem

- [How Cline's CI got compromised](https://neciudan.dev/cline-ci-got-compromised-here-is-how) — An issue triage bot that passed issue titles to an LLM was the first step in stealing npm publish tokens. (summary from the issue)
- [Minification Benchmarks](https://github.com/privatenumber/minification-benchmarks) — Compares JS minifiers; SWC leads, with Minify and Oxc close behind and faster. (summary from the issue)
- [JSLinux](https://bellard.org/jslinux/) — Fabrice Bellard's in-browser Linux VM, now with x86_64, AVX-512 and APX, including an Alpine image with Node. (summary from the issue)
- [Addressing GitHub's recent availability issues](https://github.blog/news-insights/company-news/addressing-githubs-recent-availability-issues-2/) — GitHub's response to its outages. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule) — Runtime; moving to one major a year from Node 27. · area: runtime
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0-rc/) — 6.0 RC released. · area: build-tooling
- [AdonisJS](https://mezielabs.com/articles/adonisjs-7-transformers-a-deep-dive) — Full-stack Node framework; v7 transformers covered. · area: web-frameworks
- [arktype](https://arktype.io/docs/blog/2.2) — TypeScript-syntax runtime validation; 2.2 adds `type.fn`. · area: data-validation
- [@mikro-orm/core](https://mikro-orm.io/blog/mikro-orm-7-released) — MikroORM; 7 moves to Kysely and native ESM. · area: databases-orms
- [kysely](https://www.npmjs.com/package/kysely) — Type-safe SQL query builder now under MikroORM. · area: databases-orms
- [knex](https://www.npmjs.com/package/knex) — SQL query builder MikroORM 7 dropped. · area: databases-orms
- [sqlite3](https://github.com/TryGhost/node-sqlite3) — SQLite binding; 6.0 is final and it is now unmaintained. · area: databases-orms
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3/releases/tag/v12.7.0) — Synchronous SQLite driver; 12.7 released. · area: databases-orms
- [systeminformation](https://github.com/sebhildebrandt/systeminformation) — System and hardware info library. · area: utilities
- [emittery](https://github.com/sindresorhus/emittery/releases/tag/v2.0.0) — Async event emitter; 2.0 released. · area: utilities
- [verdaccio](https://github.com/verdaccio/verdaccio#readme) — Private npm registry; 6.3 out, 7 in beta. · area: devops-infra
- [get-windows](https://github.com/sindresorhus/get-windows) — Window metadata; 9.3 released. · area: utilities
- [poku](https://poku.io/) — Cross-runtime test runner; 4.0 released. · area: testing
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 16.8 released. · area: web-frameworks
- [sqlite-js](https://github.com/sqliteai/sqlite-js) — JavaScript user-defined functions for SQLite; 1.3 released. · area: databases-orms
- [wallpaper](https://github.com/sindresorhus/wallpaper) — Desktop wallpaper setter; 7.3 released. · area: utilities
- [fnm](https://github.com/Schniz/fnm) — Rust Node version manager; 1.39.0 released. · area: cli-terminal
- [eslint](https://eslint.org/blog/2026/03/eslint-v10.0.3-released/) — Linter; 10.0.3 and 9.39.4 patches. · area: build-tooling
- [pnpm](https://pnpm.io/blog/releases/10.32) — Package manager; 10.32.0 released. · area: build-tooling
- [prisma](https://github.com/prisma/prisma/releases/tag/7.5.0) — ORM; 7.5 released. · area: databases-orms
- [Cline](https://neciudan.dev/cline-ci-got-compromised-here-is-how) — AI coding CLI compromised through its CI triage bot. · area: ai-llm
- [JSLinux](https://bellard.org/jslinux/) — Linux VM in the browser. · area: utilities

## Worth learning next

- Find and remove synchronous I/O in request paths of Node services (event-loop lag metrics help).
- Zstd dictionary compression for small, repetitive JSON payloads such as webhooks.
- Prompt injection risks when CI bots or agents read untrusted issue or PR text.

## Source

- Issue on the web: https://nodeweekly.com/issues/615
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce36451cb89ae8)
