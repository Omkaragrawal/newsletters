---
title: "Node Weekly #358: Named exports from CommonJS modules"
source: "Node Weekly"
date: 2020-10-01
topic: nodejs
tags: [node-weekly, es-modules, async-hooks, testing, postgres]
link: "https://nodeweekly.com/issues/358"
gmail_thread: "174e55f9219e422e"
---

## Summary

Node 14.13.0 lets ES modules import named exports from CommonJS modules and adds wildcard export patterns, the issue's headline change. It also explores async hooks for tracking async resources, notes V8 8.6 in beta, and lists SuperTest 5.0, Fastify 3.5 and pm2 4.5. Tutorials include notes from the Node.js Design Patterns book, CockroachDB with Sequelize and Postgres tuning with PG Extras.

## Key takeaways

- Node 14.13.0 allows `import { named } from './cjs-module.cjs'` for many CommonJS modules, adds wildcard patterns in package exports and updates libuv to 1.40.0.
- Async hooks let you follow the lifecycle of asynchronous resources, the basis for context propagation tools.
- V8 8.6 speeds up `Number.prototype.toString` and open sources its js-fuzzer.
- npm 7 beta 13 adds `--fetch-timeout`, defaulting to 5 minutes.
- PG Extras surfaces Postgres problems such as unused indexes and bloat from Node.
- npkill finds heavy `node_modules` folders so you can delete old ones.

## Links

- [Exploring Node.js Async Hooks](https://blog.appsignal.com/2020/09/30/exploring-nodejs-async-hooks.html) — Diogo Souza shows examples of using async hooks to track async resources. (summary from the issue)
- [Node v14.13.0 (Current) Released](https://nodejs.org/en/blog/release/v14.13.0/) — Adds named imports from CommonJS, wildcard export patterns and libuv 1.40.0. (summary from the issue)
- [SuperTest 5.0](https://github.com/visionmedia/supertest) — Mature SuperAgent-based library with a fluent API for testing HTTP servers. (summary from the issue)
- [V8 Release 8.6](https://v8.dev/blog/v8-release-86) — V8 8.6 beta with faster number-to-string and an open sourced fuzzer. (summary from the issue)
- [Fastify 3.5.0](https://github.com/fastify/fastify) — New release of the low-overhead web framework. (summary from the issue)

### Tutorials and Stories

- [5 TILs about Node Fundamentals from the Node Design Patterns Book](https://www.swyx.io/til-node-fundamentals-design-patterns-book/) — swyx's notes on Node fundamentals from reading Node.js Design Patterns. (summary from the issue)
- [Building a Node App with CockroachDB and Sequelize](https://www.cockroachlabs.com/docs/stable/build-a-nodejs-app-with-cockroachdb-sequelize.html) — Cockroach Labs guide to Sequelize with CockroachDB, whose support is beta-level. (summary from the issue)
- [Getting Started with Eleventy, the Static Site Generator](https://www.sitepoint.com/getting-started-with-eleventy/) — SitePoint introduction to the Node-powered Eleventy. (summary from the issue)
- [How to Fix Postgres Performance Issues with PG Extras](https://pawelurbanek.com/postgresql-fix-performance) — Introduces node-postgres-extras for diagnosing Postgres issues. (summary from the issue)

### Tools, Resources and Libraries

- [twitter-api-client](https://github.com/Silind/twitter-api-client) — Unofficial promise-based, fully typed Twitter API client. (summary from the issue)
- [DashDash](https://github.com/trentm/node-dashdash) — Light, explicit CLI option parser. (summary from the issue)
- [npm v7.0.0 Beta 13 Released](https://blog.npmjs.org/post/630626899467583488/release-v700-beta13) — Beta adding a configurable fetch timeout. (summary from the issue)
- [pm2 4.5](https://github.com/Unitech/pm2) — Release of the production process manager with built-in load balancer. (summary from the issue)
- [node-poppler](https://github.com/Fdawgs/node-poppler) — Async wrapper for the Poppler PDF library, with bundled Windows and macOS binaries. (summary from the issue)

### Golden Oldie of the Week

- [npkill](https://npkill.js.org/) — Lists `node_modules` folders by size so you can remove the ones you no longer need. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.13.0 adds named CommonJS imports and wildcard exports. · area: runtime
- [supertest](https://github.com/visionmedia/supertest) — HTTP server testing; 5.0 released. · area: testing
- [V8](https://v8.dev/) — JavaScript engine; 8.6 beta. · area: runtime
- [fastify](https://github.com/fastify/fastify) — Web framework; 3.5.0 released. · area: web-frameworks
- [sequelize](https://www.npmjs.com/package/sequelize) — SQL ORM used with CockroachDB. · area: databases-orms
- [@11ty/eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator. · area: frontend-ui
- [node-postgres-extras](https://pawelurbanek.com/postgresql-fix-performance) — Postgres diagnostics helpers for Node. · area: databases-orms
- [twitter-api-client](https://github.com/Silind/twitter-api-client) — Typed Twitter API client. · area: utilities
- [dashdash](https://github.com/trentm/node-dashdash) — CLI option parsing. · area: cli-terminal
- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 beta 13 adds --fetch-timeout. · area: build-tooling
- [pm2](https://github.com/Unitech/pm2) — Process manager; 4.5 released. · area: devops-infra
- [node-poppler](https://github.com/Fdawgs/node-poppler) — Poppler PDF wrapper. · area: utilities
- [npkill](https://github.com/voidcosmos/npkill) — Remove heavy node_modules folders. · area: cli-terminal

## Worth learning next

- AsyncLocalStorage, built on async hooks, for request-scoped context.
- How Node detects CommonJS named exports (cjs-module-lexer) and its limits.

## Source

- Issue on the web: https://nodeweekly.com/issues/358
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/174e55f9219e422e)
