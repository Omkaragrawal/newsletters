---
title: "Node Weekly #450: Native modules become 'built-ins'"
source: "Node Weekly"
date: 2022-08-11
topic: nodejs
tags: [node-weekly, worker-threads, supply-chain-security, prisma, job-queues]
link: "https://nodeweekly.com/issues/450"
gmail_thread: "1828dc82970e1ac4"
---

## Summary

Node's docs are renaming core modules to "built-ins" and dynamically linked native extensions to "addons". The issue also has a hands-on multithreading tutorial, Axel Rauschmayer on `util.parseArgs()`, GitHub's RFC on signing npm packages with Sigstore, runtime-validated Postgres results with Zod and Slonik, and Prisma 4.2.0 adding preview tracing. The newsletter then took a week off, returning on August 25.

## Key takeaways

- Terminology change: Node core modules are now "built-ins" and compiled native extensions are "addons".
- Worker threads help with CPU-bound work; I/O is already handled off the main thread by libuv.
- `util.parseArgs()` (added in Node 18.3) parses CLI arguments without a third-party dependency.
- GitHub opened an npm RFC for signing packages with Sigstore so users can verify where a package was built.
- Zod schemas plus Slonik give Postgres query results both static types and runtime checks.
- Prisma 4.2.0 adds preview tracing of requests across services with waterfall views; BullMQ offers a Redis-based distributed queue.

## Links

### Articles

- [How To Use Multithreading in Node.js](https://www.digitalocean.com/community/tutorials/how-to-use-multithreading-in-node-js) — A hands-on guide to how Node uses threads internally and when worker threads help. (summary from the issue)
- [Parsing Command Line Arguments with util.parseArgs()](https://2ality.com/2022/08/node-util-parseargs.html) — A technical look at the CLI parsing utility added in Node 18.3. (summary from the issue)
- [GitHub Seeks Feedback on Improving npm Security with Sigstore](https://github.blog/2022-08-08-new-request-for-comments-on-improving-npm-security-with-sigstore-is-now-open/) — GitHub asks for input on using Sigstore to sign npm packages and verify their origin. (summary from the issue)
- [npm RFC #626](https://github.com/npm/rfcs/pull/626) — The RFC pull request where the Sigstore feedback is gathered. (summary from the issue)
- [Sigstore](https://www.sigstore.dev/) — The open standard for signing and verifying software artifacts. (summary from the issue)
- [No More 'Native Modules' for Node.js. Sort of.](https://github.com/nodejs/node/pull/44135) — The Node PR renaming core modules to "built-ins" and native extensions to "addons". (summary from the issue)
- [Validating Postgres Results and Inferring Query Static Types](https://contra.com/p/gkOQlbLq-validating-postgre-sql-query-results-using-runtime-checks) — Shows how Zod and Slonik together give Postgres results static types plus runtime validation. (summary from the issue)
- [Zod](https://zod.dev/) — The schema validation library used in the article. (summary from the issue)
- [Slonik](https://github.com/gajus/slonik) — The Postgres client used in the article. (summary from the issue)
- [How to Connect AdminJS to an Existing Node App](https://medium.com/adminjs/how-to-connect-adminjs-to-an-existing-node-js-express-typescript-mongodb-application-eb25dc375de5) — Walkthrough for adding an auto-generated admin panel to an existing Express, TypeScript and MongoDB app. (summary from the issue)
- [AdminJS](https://adminjs.co/) — Home page of the admin panel library. (summary from the issue)

### Code and tools

- [Prisma 4.2.0](https://github.com/prisma/prisma/releases/tag/4.2.0) — Adds preview support for tracing requests across services with waterfall-style views. (summary from the issue)
- [Foal 2.10](https://foalts.org/) — A TypeScript all-in-one web framework with a CLI, testing tools, auth, an ORM, GraphQL and uploads. (summary from the issue)
- [Foal GitHub repo](https://github.com/FoalTS/foal) — Source code for Foal. (summary from the issue)
- [Nodewood 1.0](https://nodewood.com/blog/nodewood-1-0-official-full-release/) — A commercial Node SaaS starter kit that may save setup time if its features fit. (summary from the issue)
- [Nodewood features](https://nodewood.com/#features) — The feature list of the starter kit. (summary from the issue)
- [Sync Scroll](https://marketplace.visualstudio.com/items?itemName=dqisme.sync-scroll) — A VS Code extension that scrolls split panes together, handy for comparing files. (summary from the issue)
- [BullMQ](https://github.com/taskforcesh/bullmq) — A reliable distributed job queue for Node backed by Redis. (summary from the issue)

### Quick releases

- [N|Solid 4.8.0](https://nodesource.com/blog/announcing-NSolid-version-4.8.0) — A new release of NodeSource's Node runtime for production monitoring. (summary from the issue)
- [Pino 8.4](https://github.com/pinojs/pino) — A fast JSON logger. (summary from the issue)
- [Fastify 4.4](https://github.com/fastify/fastify) — A fast, low-overhead web framework. (summary from the issue)
- [node-mssql 9.0](https://github.com/tediousjs/node-mssql) — A Microsoft SQL Server client for Node. (summary from the issue)
- [NodeBB 2.4](https://github.com/NodeBB/NodeBB) — Forum software built on Node. (summary from the issue)
- [php-parser 3.1](https://github.com/glayzzle/php-parser) — Turns PHP code into an AST. (summary from the issue)
- [Emittery 0.12](https://github.com/sindresorhus/emittery) — A simple async event emitter. (summary from the issue)
- [dnt 0.30](https://github.com/denoland/dnt) — Builds npm packages from Deno code. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; docs rename core modules to built-ins and native extensions to addons. · area: runtime
- [Sigstore](https://www.sigstore.dev/) — Signing and verification standard proposed for npm packages. · area: security
- [zod](https://zod.dev/) — TypeScript-first schema validation. · area: data-validation
- [slonik](https://github.com/gajus/slonik) — Postgres client with type-safe query building. · area: databases-orms
- [AdminJS](https://adminjs.co/) — Auto-generated admin panel for Node apps. · area: web-frameworks
- [prisma](https://github.com/prisma/prisma) — ORM; 4.2.0 adds preview distributed tracing. · area: databases-orms
- [Foal](https://github.com/FoalTS/foal) — TypeScript all-in-one web framework; 2.10 released. · area: web-frameworks
- [Nodewood](https://nodewood.com/) — Commercial Node SaaS starter kit; 1.0 released. · area: web-frameworks
- [Sync Scroll](https://marketplace.visualstudio.com/items?itemName=dqisme.sync-scroll) — VS Code extension that syncs scrolling in split panes. · area: utilities
- [bullmq](https://github.com/taskforcesh/bullmq) — Redis-based distributed job queue. · area: messaging-queues
- [N|Solid](https://nodesource.com/blog/announcing-NSolid-version-4.8.0) — NodeSource's monitored Node runtime; 4.8.0 released. · area: observability
- [pino](https://github.com/pinojs/pino) — Fast JSON logger; 8.4 released. · area: observability
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.4 released. · area: web-frameworks
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 9.0 released. · area: databases-orms
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 2.4 released. · area: web-frameworks
- [php-parser](https://github.com/glayzzle/php-parser) — PHP to AST parser; 3.1 released. · area: utilities
- [emittery](https://github.com/sindresorhus/emittery) — Async event emitter; 0.12 released. · area: utilities
- [dnt](https://github.com/denoland/dnt) — Deno-to-npm build tool; 0.30 released. · area: build-tooling

## Worth learning next

- Worker threads versus child processes versus clustering for CPU-heavy Node work.
- End-to-end type safety for SQL results with runtime validation (Zod, Slonik).
- BullMQ patterns for retries, rate limiting and delayed jobs.

## Source

- Issue on the web: https://nodeweekly.com/issues/450
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1828dc82970e1ac4)
