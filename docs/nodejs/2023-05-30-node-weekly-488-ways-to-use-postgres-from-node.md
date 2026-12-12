---
title: "Node Weekly #488: All the ways to use Postgres from Node"
source: "Node Weekly"
date: 2023-05-30
topic: nodejs
tags: [node-weekly, postgres, orm, fastify, http-security]
link: "https://nodeweekly.com/issues/488"
gmail_thread: "1886d22f1ad6ca17"
---

## Summary

Fireship's fast video tour of eight Postgres ORMs and query tools leads this issue, followed by an advanced Fastify guide on hooks, middleware and decorators. Deno Deploy can now import Node built-ins, Snyk explains the security impact of HTTP response headers with Helmet, and npmjs.com gets accessibility fixes. Tools include Bebop 2.7 for typesafe binary serialization, Got 13, node-oracledb 6.0 with a pure-JS thin mode, TJ's migrate 2.0, axios-token-manager and CSV Parse.

## Key takeaways

- There are many ways to talk to Postgres from Node, from raw drivers to query builders to full ORMs; the video compares eight quickly.
- Fastify's hooks, decorators and middleware support let you migrate from Express gradually.
- Helmet sets security-related HTTP response headers for Express apps; know what each header does before relying on it.
- Got 13 requires Node 16 and disables Unix socket support by default.
- node-oracledb 6.0 adds a pure JavaScript thin mode that needs no Oracle client libraries; thick mode still does.
- migrate 2.0 is a database-agnostic migration runner; you supply the up and down logic.

## Links

- ['I Tried 8 Different Postgres ORMs'](https://www.youtube.com/watch?v=4QN1BzxF8wM) — Fireship's nine-minute, meme-heavy tour of ways to use Postgres (hosted on Neon) from a JavaScript backend. (summary from the issue)
- [Postgres Weekly](https://postgresweekly.com/) — Cooper Press's sister newsletter for Postgres users. (summary from the issue)
- [Advanced Fastify: Hooks, Middleware, and Decorators](https://blog.appsignal.com/2023/05/24/advanced-fastify-hooks-middleware-and-decorators.html) — Damilola Olatunji covers Fastify's higher-level concepts and incremental migration from Express. (summary from the issue)
- [Color Names](https://github.com/meodai/color-names) — David Aerne's list of 30,126 handpicked color names. (summary from the issue)

### In brief

- [Deno Deploy supports importing Node.js built-in modules](https://deno.com/blog/node-builtins-on-deploy) — Deno Deploy can now import `http`, `fs`, `path` and other Node built-ins, easing ports of Node apps. (summary from the issue)
- [Security implications of HTTP response headers](https://snyk.io/blog/security-implications-of-http-response-headers/) — Snyk explains what common response headers do for security and how Helmet sets them in Express. (summary from the issue)
- [Accessibility improvements for npmjs.com](https://github.blog/changelog/2023-05-16-accessibility-improvements-for-npmjs-com/) — GitHub's changelog on several accessibility fixes to the npm website. (summary from the issue)

### Articles

- [Deploying Vanilla Node.js Apps on Fly.io](https://fly.io/blog/vanilla-candy-sprinkles/) — Sam Ruby's "Vanilla with Candy Sprinkles" post on deploying plain Node apps to Fly.io quickly. (summary from the issue)
- [Building a RESTful API with Fastify, MongoDB and Mongoose](https://www.youtube.com/watch?v=ACVBMrgdXgE) — Kevin Cunningham's first video in a planned series on building an API. (summary from the issue)
- [Building an API code (first video)](https://github.com/doingandlearning/building-an-api/tree/first-video) — The code that accompanies the first video. (summary from the issue)

### Code and tools

- [Bebop 2.7 release](https://github.com/betwixt-labs/bebop/releases/tag/v2.7.0) — Schema-based, typesafe binary serialization with code generation for many languages, including TypeScript, and a built-in REPL. (summary from the issue)
- [Got 13](https://github.com/sindresorhus/got) — The HTTP request library's v13 requires Node 16 and turns off Unix socket support by default. (summary from the issue)
- [Got 13.0.0 release notes](https://github.com/sindresorhus/got/releases/tag/v13.0.0) — Details of the breaking changes in Got 13. (summary from the issue)
- [node-oracledb 6.0: A Pure JS Oracle Database Driver](https://medium.com/@sharad-chandran/usher-in-a-new-era-with-the-node-oracledb-6-0-pure-javascript-thin-driver-e10e2af693b2) — Sharad Chandran introduces the 6.0 release with thin and thick modes; thick mode needs Oracle client libraries. (summary from the issue)
- [Choosing between thin and thick modes in node-oracledb 6.0](https://itnext.io/how-do-i-choose-between-thin-and-thick-modes-in-node-oracledb-6-0-c516d202a71f) — A guide to picking a mode. (summary from the issue)
- [Migrate 2.0](https://github.com/tj/node-migrate) — TJ Holowaychuk's abstract migrations framework that doesn't tie you to any database. (summary from the issue)
- [axios-token-manager](https://github.com/mickeypuri/axios-token-manager) — Caches auth tokens for their validity period and refreshes them transparently, even if revoked early. (summary from the issue)
- [CSV Parse](https://csv.js.org/parse/) — Adaltas' parser that extends Node's transform stream API to turn CSV into arrays or objects. (summary from the issue)
- [CSV project examples](https://csv.js.org/project/examples/) — Examples across the CSV library suite. (summary from the issue)
- [Jest Puppeteer 9.0](https://github.com/argos-ci/jest-puppeteer/) — A Jest preset for end-to-end tests with Puppeteer. (summary from the issue)
- [sequelize-paranoid-delete](https://github.com/ReMatter/sequelize-paranoid-delete) — Adds `onDelete` behaviour to Sequelize's paranoid (soft delete) mode. (summary from the issue)
- [node-xlsx](https://github.com/mgcrea/node-xlsx) — Parses and builds Excel files in Node. (summary from the issue)

## Packages and tools

- [Fastify](https://www.npmjs.com/package/fastify) — Web framework with hooks, decorators and middleware support. · area: web-frameworks
- [color-names](https://github.com/meodai/color-names) — Large list of named colors. · area: utilities
- [Deno](https://deno.com/) — Runtime; Deno Deploy now imports Node built-ins. · area: runtime
- [helmet](https://www.npmjs.com/package/helmet) — Sets security-related HTTP headers in Express. · area: security
- [Mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM used in the Fastify API video. · area: databases-orms
- [Bebop](https://bebop.sh/) — Typesafe binary serialization with code generation; 2.7 released. · area: utilities
- [Got](https://github.com/sindresorhus/got) — HTTP request library; 13 requires Node 16. · area: http-networking
- [oracledb](https://www.npmjs.com/package/oracledb) — Oracle Database driver; 6.0 adds a pure JS thin mode. · area: databases-orms
- [migrate](https://github.com/tj/node-migrate) — Abstract migrations framework; 2.0 released. · area: databases-orms
- [axios-token-manager](https://github.com/mickeypuri/axios-token-manager) — Caches and refreshes Axios auth tokens. · area: http-networking
- [csv-parse](https://csv.js.org/parse/) — Stream-based CSV parser. · area: utilities
- [jest-puppeteer](https://github.com/argos-ci/jest-puppeteer/) — Jest preset for Puppeteer tests; 9.0 released. · area: testing
- [sequelize-paranoid-delete](https://github.com/ReMatter/sequelize-paranoid-delete) — onDelete support for Sequelize paranoid mode. · area: databases-orms
- [node-xlsx](https://github.com/mgcrea/node-xlsx) — Excel file parser and builder. · area: utilities

## Worth learning next

- Comparing pg, postgres.js, Kysely, Drizzle and Prisma for a Postgres-backed Node service.
- Which security headers matter for JSON APIs versus HTML apps, and how Helmet's defaults fit.

## Source

- Issue on the web: https://nodeweekly.com/issues/488
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1886d22f1ad6ca17)
