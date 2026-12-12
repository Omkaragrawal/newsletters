---
title: "Node Weekly #541: Node.js v22.5 includes SQLite, but.."
source: "Node Weekly"
date: 2024-07-23
topic: nodejs
tags: [node-weekly, nodejs-releases, sqlite, child-process, event-loop, pnpm]
link: "https://nodeweekly.com/issues/541"
gmail_thread: "190e09f83066f665"
---

## Summary

Node v22.5.0 exposed WebSocket in `node:http` and shipped `node:sqlite`, but a serious bug meant users should install v22.5.1 instead, and a post mortem explains how the Current line let it through. Val Town found Node could only spawn about 40 child processes per second, far behind Deno and Bun, and argues it can be improved. Other pieces cover not blocking the event loop and pnpm support on Heroku, with tools such as MikroORM 6.3's schema-first mode, Docmost, Chartbrew and fdir.

## Key takeaways

- Skip Node v22.5.0; use v22.5.1, which fixes the show-stopping bug (exit handlers not being called was one symptom).
- v22.5 adds the experimental `node:sqlite` module and exposes the WebSocket client.
- "Current" release lines can ship breaking bugs; production should stay on LTS.
- Val Town measured roughly 40 spawned processes per second in Node versus much higher rates in Deno and Bun.
- Heroku's Node buildpack now supports pnpm, saving disk space and install time.
- MikroORM 6.3 can generate entity definitions from an existing database (schema first).

## Links

- [Node.js v22.5.0 (Current) Released – But Don't Install It!](https://nodejs.org/en/blog/release/v22.5.0) — Adds WebSocket in `node:http` and `node:sqlite`, but carries a serious bug, so v22.5.1 is the one to use. (summary from the issue)
- [Node is embedding SQLite (PR)](https://github.com/nodejs/node/pull/53752) — The pull request that added SQLite to Node. (summary from the issue)
- [Node v22.5.1](https://nodejs.org/en/blog/release/v22.5.1) — The follow-up release that fixes the v22.5.0 regression. (summary from the issue)
- [A Post Mortem of What Broke Node v22.5.0](https://github.com/nodejs/node/pull/53934) — Yagiz Nizipli and others explain how the Current line shipped a show-stopping bug in v22.5.0. (summary from the issue)
- [Understanding how Node.js release lines work](https://nodesource.com/blog/understanding-how-node-js-release-lines-work/) — NodeSource explains Current versus LTS release lines. (summary from the issue)
- [Node 22 exit handler never called](https://photostructure.com/coding/node-22-exit-handler-never-called/) — Matthew McEachen describes running into the v22.5.0 bug. (summary from the issue)
- [Why is Spawning a New Process in Node So Slow?](https://blog.val.town/blog/node-spawn-performance/) — Val Town found Node managed about 40 process spawns a second versus far more in Deno and Bun, and argues Node can do better. (summary from the issue)
- [A Practical Guide to Not Blocking the Event Loop](https://www.bbss.dev/posts/eventloop/) — Slava Knyazev on synchronous versus asynchronous work in a single thread and why non-blocking code matters. (summary from the issue)
- [Using pnpm on Heroku](https://blog.heroku.com/using-pnpm-on-heroku) — Heroku's Node buildpack now supports pnpm. (summary from the issue)

### Code and tools

- [MikroORM 6.3: Schema First?](https://mikro-orm.io/blog/mikro-orm-6-3-released) — TypeScript ORM release adding polish and a schema-first option that generates entities from the database. (summary from the issue)
- [MikroORM schema-first guide](https://mikro-orm.io/docs/schema-first-guide) — Docs for the schema-first workflow. (summary from the issue)
- [Docmost](https://docmost.com/) — An open-source, Notion-like collaborative wiki built with NestJS. (summary from the issue)
- [Chartbrew 3.7](https://github.com/chartbrew/chartbrew) — Open-source Node tool that connects to many data sources and builds live charts and dashboards. (summary from the issue)
- [fdir 6.2](https://github.com/thecodrr/fdir) — A fast directory crawler with sync and async APIs. (summary from the issue)
- [OpenAI Node v4.53.0](https://github.com/openai/openai-node/releases/tag/v4.53.0) — The official OpenAI library adds support for `gpt-4o-mini`. (summary from the issue)
- [smol-toml 1.3](https://github.com/squirrelchat/smol-toml) — Small, fast TOML parser and serializer, now shipping native ESM plus a single-file CJS build. (summary from the issue)
- [exiftool-vendored 28.0](https://github.com/photostructure/exiftool-vendored.js/releases/tag/v28.0.0) — Cross-platform ExifTool access for reading and writing media metadata. (summary from the issue)
- [Poolifier 4.1](https://github.com/poolifier/poolifier) — Worker pools built on `worker_threads` and `cluster`. (summary from the issue)
- [pnpm 9.6](https://github.com/pnpm/pnpm/releases/tag/v9.6.0) — Release of the fast, disk-efficient package manager. (summary from the issue)
- [file-type 19.3](https://github.com/sindresorhus/file-type) — Detects the file type of a buffer. (summary from the issue)
- [np 10.0.7](https://github.com/sindresorhus/np) — A friendlier `npm publish`. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.5.1) — Runtime; 22.5.0 adds node:sqlite and WebSocket but has a serious bug fixed in 22.5.1. · area: runtime
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.6.0) — Package manager; 9.6 released and now supported on Heroku. · area: build-tooling
- [Heroku](https://blog.heroku.com/using-pnpm-on-heroku) — Platform whose Node buildpack now supports pnpm. · area: devops-infra
- [@mikro-orm/core](https://mikro-orm.io/) — TypeScript ORM; 6.3 adds schema-first generation. · area: databases-orms
- [Docmost](https://docmost.com/) — Open-source wiki built on NestJS. · area: utilities
- [@nestjs/core](https://nestjs.com/) — NestJS framework Docmost is built with. · area: web-frameworks
- [chartbrew](https://github.com/chartbrew/chartbrew) — Dashboard builder; 3.7 released. · area: observability
- [fdir](https://github.com/thecodrr/fdir) — Fast directory crawler; 6.2 released. · area: utilities
- [openai](https://github.com/openai/openai-node/releases/tag/v4.53.0) — OpenAI API client; 4.53.0 adds gpt-4o-mini. · area: ai-llm
- [smol-toml](https://github.com/squirrelchat/smol-toml) — TOML parser; 1.3 is a dual ESM/CJS package. · area: utilities
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js/releases/tag/v28.0.0) — ExifTool wrapper; 28.0 released. · area: utilities
- [poolifier](https://github.com/poolifier/poolifier) — Worker and cluster pools; 4.1 released. · area: runtime
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 19.3 released. · area: utilities
- [np](https://github.com/sindresorhus/np) — Better npm publish; 10.0.7 released. · area: build-tooling

## Worth learning next

- How `child_process.spawn` works under libuv and ways to cut spawn overhead (worker pools, long-lived subprocesses).
- Trying `node:sqlite` for local caches and tests.
- Choosing Current versus LTS lines for production and CI.

## Source

- Issue on the web: https://nodeweekly.com/issues/541
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/190e09f83066f665)
