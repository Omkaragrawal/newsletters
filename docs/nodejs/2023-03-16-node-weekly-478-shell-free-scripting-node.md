---
title: "Node Weekly #478: Shell-free scripting from Node"
source: "Node Weekly"
date: 2023-03-16
topic: nodejs
tags: [node-weekly, nodejs-releases, cli, orm, debugging]
link: "https://nodeweekly.com/issues/478"
gmail_thread: "186eb1eafeaad850"
---

## Summary

Execa 7.1 adds a `$` method for zx-style scripts without a shell, and Turbowatch arrives as a faster, more capable alternative to Nodemon. Node 19.8.0 adds `Buffer.copyBytesFrom` and `fs.openAsBlob` but has a crash regression, so 19.8.1 is the one to install; Electron turns ten and Dependabot now supports npm 9 lockfiles. Articles cover Cloudflare's SEO tool built on Workers, D1 and Queues and debugging segfaults, and tools include Voici.js for terminal tables, Mongoose 7, Drizzle ORM, MiniSearch and find-my-way.

## Key takeaways

- Skip Node 19.8.0: it has a crash regression fixed in 19.8.1, which adds `Buffer.copyBytesFrom` and `fs.openAsBlob`.
- Execa 7.1's `$` gives zx-style scripting while avoiding a shell, which sidesteps quoting and injection issues.
- GitHub's dependency graph and Dependabot now understand package-lock.json files written by npm 9.
- Cloudflare built Prospector, an open source content monitor, on Workers, D1, Queues and the Hono framework.
- Drizzle is a type-safe ORM that stays close to SQL instead of hiding it.
- find-my-way is the radix-tree HTTP router used by Fastify and Restify.

## Links

- [Shell-Free Scripts with Execa 7.1](https://itnext.io/shell-free-scripts-with-execa-7-885fb3b42f83) — Explains Execa 7.1's new `$` method for writing zx-style scripts with the process execution library. (summary from the issue)
- [Execa 7.1.0 release](https://github.com/sindresorhus/execa/releases/tag/v7.1.0) — Release notes for the `$` feature. (summary from the issue)
- [Turbowatch: File Change Detector and Task Orchestrator](https://github.com/gajus/turbowatch) — A fast file watcher and task runner pitched as a more capable Nodemon, with many README examples. (summary from the issue)
- [Node v19.8 (Current) Released](https://nodejs.org/en/blog/release/v19.8.0) — Minor release with `Buffer.copyBytesFrom` and `fs.openAsBlob`; it has a crash regression. (summary from the issue)
- [Node v19.8.1](https://nodejs.org/en/blog/release/v19.8.1) — The follow-up release that fixes the 19.8.0 crash. (summary from the issue)
- [Issue: 19.8.0 crash regression](https://github.com/nodejs/node/issues/47096) — The bug report for the crash introduced in 19.8.0. (summary from the issue)

### In brief

- [10 years of Electron](https://www.electronjs.org/blog/10-years-of-electron) — The Electron project looks back on its tenth birthday. (summary from the issue)
- [Dependency graph and Dependabot support npm v9](https://github.blog/changelog/2023-03-10-dependency-graph-and-dependabot-support-npm-v9/) — GitHub now parses package-lock.json files produced by npm 9. (summary from the issue)
- [My favorite npm packages](https://www.silvestar.codes/articles/my-favorite-npm-packages/) — Silvestar Bistrović shares a personal list of npm packages he relies on. (summary from the issue)

### Articles

- [How Cloudflare Built an SEO Tool on Workers, D1, and Queues](https://blog.cloudflare.com/how-we-built-an-open-source-seo-tool-using-workers-d1-and-queues/) — Cloudflare describes building Prospector, an open source site content monitor, on its own platform with Hono. (summary from the issue)
- [Prospector template](https://github.com/cloudflare/workers-sdk/tree/main/templates/worker-prospector) — The source for Cloudflare's Prospector tool. (summary from the issue)
- [How to Debug Node Segmentation Faults](https://httptoolkit.com/blog/how-to-debug-node-segfaults/) — Tim Perry gives practical steps for diagnosing cryptic segfaults in Node. (summary from the issue)
- [Unlock the Power of AI with Defer and Next.js 13](https://www.youtube.com/watch?v=kHsTp2LENUI) — Jack Herrington's video using the Defer background job platform with Next.js 13. (summary from the issue)

### Code and tools

- [Voici.js 2.0: Library for Printing Data on the Terminal](https://lars-waechter.gitbook.io/voici.js/) — Prints tables in the terminal with column sizing, sorting and row and column styling. (summary from the issue)
- [Introducing Mongoose 7](https://thecodebarbarian.com/introducing-mongoose-7.html) — Valeri Karpov walks through the changes in Mongoose 7, which he calls a modest feature release. (summary from the issue)
- [Drizzle: An ORM That Lets You Just Write SQL](https://www.propelauth.com/post/drizzle-an-orm-that-lets-you-just-write-sql) — Introduces Drizzle, a type-safe ORM that sits between raw SQL and heavy abstraction. (summary from the issue)
- [MiniSearch](https://github.com/lucaong/minisearch) — A small in-memory full-text search engine for browser and Node. (summary from the issue)
- [Find My Way](https://github.com/delvedor/find-my-way) — A fast radix-tree HTTP router used by Fastify and Restify. (summary from the issue)
- [Jasmine 4.6 release notes](https://github.com/jasmine/jasmine/blob/main/release_notes/4.6.0.md) — What changed in Jasmine 4.6. (summary from the issue)

## Packages and tools

- [Execa](https://github.com/sindresorhus/execa) — Process execution library; 7.1 adds a `$` scripting method. · area: cli-terminal
- [Turbowatch](https://github.com/gajus/turbowatch) — File change detector and task orchestrator, a Nodemon alternative. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 19.8.0 adds Buffer.copyBytesFrom and fs.openAsBlob, use 19.8.1. · area: runtime
- [Electron](https://www.electronjs.org/) — Desktop app framework, now ten years old. · area: frontend-ui
- [Hono](https://hono.dev/) — Small web framework for edge runtimes, used in Prospector. · area: web-frameworks
- [Defer](https://www.defer.run/) — Commercial background job platform for Node. · area: messaging-queues
- [Voici.js](https://github.com/larswaechter/voici.js) — Terminal table printing with sizing, sorting and styling; 2.0 released. · area: cli-terminal
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 7.0 released. · area: databases-orms
- [Drizzle ORM](https://github.com/drizzle-team/drizzle-orm) — Type-safe, SQL-like ORM for TypeScript. · area: databases-orms
- [MiniSearch](https://github.com/lucaong/minisearch) — In-memory full-text search engine. · area: utilities
- [find-my-way](https://github.com/delvedor/find-my-way) — Radix-tree HTTP router. · area: http-networking
- [pm2](https://github.com/Unitech/pm2) — Production process manager; 5.3 released. · area: devops-infra
- [discord.js](https://github.com/discordjs/discord.js) — Discord API library; 14.8 released. · area: utilities
- [cron](https://github.com/kelektiv/node-cron) — Runs tasks on a schedule; 2.3 released. · area: utilities
- [Jasmine](https://github.com/jasmine/jasmine) — Testing framework for browsers and Node; 4.6 released. · area: testing
- [Javet](https://github.com/caoccao/Javet) — Runs V8 and Node from Java; 2.1 released. · area: runtime
- [Lambda API](https://github.com/jeremydaly/lambda-api) — Lightweight web framework for serverless apps; 1.0.1 released. · area: web-frameworks
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres-backed job queue; 8.4.2 released. · area: messaging-queues
- [NodeBB](https://github.com/NodeBB/NodeBB) — Node forum software; 2.8.8 released. · area: web-frameworks
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 7.29.3 released. · area: build-tooling

## Worth learning next

- Writing safe operational scripts in Node with Execa or zx instead of Bash.
- Drizzle versus Prisma and Kysely for type-safe SQL in TypeScript backends.

## Source

- Issue on the web: https://nodeweekly.com/issues/478
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/186eb1eafeaad850)
