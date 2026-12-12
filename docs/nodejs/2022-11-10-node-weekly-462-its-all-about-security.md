---
title: "Node Weekly #462: It's all about security"
source: "Node Weekly"
date: 2022-11-10
topic: nodejs
tags: [node-weekly, security, security-releases, typescript, job-queues]
link: "https://nodeweekly.com/issues/462"
gmail_thread: "184629bcad6671f1"
---

## Summary

The Node project publishes an official security best practices guide, and security releases 19.0.1, 18.12.1, 16.18.1 and 14.21.1 fix two X.509 certificate verification flaws and a DNS rebinding protection bug. Hapi 21 modernises with Node 18 and ESM support, and articles cover MongoDB Atlas with Azure Functions, deploying to several clouds, TypeScript with Node and Mongoose 6.5. Tools include Agenda 5 for MongoDB-backed job scheduling and Soul, a REST and realtime server for SQLite.

## Key takeaways

- Read the official Node.js security best practices guide: it maps the main threats (DoS, request smuggling, prototype pollution, supply chain and more) to mitigations.
- Update to 19.0.1, 18.12.1, 16.18.1 or 14.21.1: two X.509 verification flaws and an inspector rebinding bug with invalid octal IPs are fixed.
- Hapi 21 supports Node 18 and ESM and still has no external dependencies.
- Mongoose 6.5's `castObject()` and `applyDefaults()` apply a schema to plain objects.
- Agenda 5 (MongoDB-backed, needs MongoDB 4.0+) handles repeatable and delayed jobs; Bull is the Redis-based option for heavier loads.
- Soul exposes a SQLite file over REST and WebSockets with one command.

## Links

### Top stories

- [Node.js Security Best Practices](https://nodejs.org/en/docs/guides/security/) — A new official guide covering the main threats to Node apps and how to mitigate them. (summary from the issue)
- [Node Security Releases: 19.0.1, 18.12.1, 16.18.1 and 14.21.1](https://nodejs.org/en/blog/vulnerability/november-2022-security-releases/) — Fixes two X.509 certificate verification flaws and a rebinding protection bug that accepted invalid octal IP addresses. (summary from the issue)
- [Hapi 21](https://github.com/hapijs/hapi) — A modernisation release of the dependency-free framework with Node 18 and ESM support. (summary from the issue)
- [Hapi v21.0.0 release notes](https://github.com/hapijs/hapi/releases/tag/v21.0.0) — Details of the Hapi 21 release. (summary from the issue)

### Articles

- [Getting Started with MongoDB Atlas and Azure Functions using Node.js](https://www.thepolyglotdeveloper.com/2022/11/getting-started-mongodb-atlas-azure-functions-nodejs/) — Uses MongoDB's managed database with Azure Functions to avoid self-managed infrastructure. (summary from the issue)
- [Deploying a Simple Node App on Several Cloud Providers](https://medium.com/eleven-sh/deploying-a-simple-node-js-app-with-https-on-cloud-providers-in-2022-heroku-render-fly-io-aws-9358294803c5) — The author tries Heroku, Render, Fly.io and AWS, including the errors and dead ends, without picking a winner. (summary from the issue)
- [Using TypeScript with Node.js](https://www.robinwieruch.de/typescript-node/) — Robin Wieruch's primer on tsc, ts-node and types such as those for Express. (summary from the issue)
- [What's New in Mongoose 6.5: castObject() and applyDefaults()](https://thecodebarbarian.com/whats-new-in-mongoose-6-5-castobject-applydefaults.html) — New methods for applying Mongoose schemas to plain JavaScript objects. (summary from the issue)
- [Why Your Node Backend Needs an API Layer and How to Build It](https://semaphoreci.com/blog/node-js-api-layer) — Semaphore article on why a Node backend benefits from an API layer and how to build one, going by its title; the issue adds no description. (summary from the issue)
- [Learning Good Habits by Watching a Staff Software Consultant](https://blog.testdouble.com/posts/2022-11-09-what-i-learned-watching-a-staff-consultant/) — Test Double post on habits learned from watching a staff consultant work, going by its title; the issue adds no description. (summary from the issue)

### Code and tools

- [Agenda 5.0](https://github.com/agenda/agenda) — Lightweight MongoDB-backed job scheduling with repeatable and delayed jobs and optional UI and REST frontends; v5 needs MongoDB 4.0+. (summary from the issue)
- [Bull](https://www.npmjs.com/package/bull) — A Redis-based queue suggested for heavier needs. (summary from the issue)
- [safe-json-value 1.9](https://github.com/ehmicky/safe-json-value) — Keeps JSON serialisation from throwing or silently changing types or values. (summary from the issue)
- [Soul](https://github.com/thevahidal/soul) — `soul -d database.db -p 8000` exposes a SQLite database over REST and WebSocket APIs. (summary from the issue)
- [Nest 9.2](https://nestjs.com/) — The mature server-side framework keeps improving. (summary from the issue)
- [NestJS screencast](https://www.youtube.com/watch?v=GHTA143_b-s) — A three-hour introduction to Nest. (summary from the issue)
- [NestJS GitHub repo](https://github.com/nestjs/nest) — Source code for Nest. (summary from the issue)
- [Leoric 2.9](https://leoric.js.org/) — An Active Record-style ORM for MySQL, Postgres and SQLite. (summary from the issue)
- [Leoric GitHub repo](https://github.com/cyjake/leoric) — Source code for Leoric. (summary from the issue)

### Releases

- [Prisma 4.6](https://github.com/prisma/prisma/releases/tag/4.6.0) — ORM release with well-written notes. (summary from the issue)
- [Strapi 4.5](https://strapi.io/blog/announcing-strapi-v4.5) — Release of the Node headless CMS. (summary from the issue)
- [pnpm 7.15](https://github.com/pnpm/pnpm/releases/tag/v7.15.0) — Fast, disk-efficient package manager. (summary from the issue)
- [ws 8.11](https://github.com/websockets/ws) — WebSocket client and server library. (summary from the issue)
- [Slonik 33.0](https://github.com/gajus/slonik) — Type-safe Postgres client. (summary from the issue)
- [HyperExpress 6.5.2](https://github.com/kartikk221/hyper-express) — High-performance HTTP server built on uWebSockets.js. (summary from the issue)
- [Zip It and Ship It 8.1](https://github.com/netlify/zip-it-and-ship-it) — Prepares Node Lambda functions for deployment. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; security releases 19.0.1, 18.12.1, 16.18.1 and 14.21.1. · area: runtime
- [@hapi/hapi](https://github.com/hapijs/hapi) — Dependency-free web framework; 21 adds Node 18 and ESM support. · area: web-frameworks
- [MongoDB Atlas](https://www.thepolyglotdeveloper.com/2022/11/getting-started-mongodb-atlas-azure-functions-nodejs/) — Managed MongoDB used with Azure Functions. · area: databases-orms
- [ts-node](https://www.npmjs.com/package/ts-node) — Runs TypeScript directly in Node. · area: build-tooling
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 6.5 adds castObject() and applyDefaults(). · area: databases-orms
- [agenda](https://github.com/agenda/agenda) — MongoDB-backed job scheduler; 5.0 needs MongoDB 4.0+. · area: messaging-queues
- [bull](https://www.npmjs.com/package/bull) — Redis-based job queue. · area: messaging-queues
- [safe-json-value](https://github.com/ehmicky/safe-json-value) — Safe JSON serialisation; 1.9 released. · area: utilities
- [Soul](https://github.com/thevahidal/soul) — REST and realtime server for SQLite. · area: databases-orms
- [@nestjs/core](https://github.com/nestjs/nest) — NestJS framework; 9.2 released. · area: web-frameworks
- [leoric](https://github.com/cyjake/leoric) — Active Record ORM; 2.9 released. · area: databases-orms
- [prisma](https://github.com/prisma/prisma) — ORM; 4.6 released. · area: databases-orms
- [strapi](https://strapi.io/blog/announcing-strapi-v4.5) — Headless CMS; 4.5 released. · area: web-frameworks
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 7.15 released. · area: build-tooling
- [ws](https://github.com/websockets/ws) — WebSocket library; 8.11 released. · area: http-networking
- [slonik](https://github.com/gajus/slonik) — Postgres client; 33.0 released. · area: databases-orms
- [hyper-express](https://github.com/kartikk221/hyper-express) — uWebSockets.js-based HTTP server; 6.5.2 released. · area: web-frameworks
- [@netlify/zip-it-and-ship-it](https://github.com/netlify/zip-it-and-ship-it) — Function packaging for Lambda; 8.1 released. · area: devops-infra

## Worth learning next

- Work through the official Node security guide against one of your services.
- Choosing a job queue: MongoDB-backed Agenda versus Redis-backed Bull/BullMQ versus Postgres pg-boss.

## Source

- Issue on the web: https://nodeweekly.com/issues/462
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184629bcad6671f1)
