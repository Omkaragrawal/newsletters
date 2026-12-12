---
title: "Node Weekly #407: What to consider when picking a Node.js framework"
source: "Node Weekly"
date: 2021-09-30
topic: nodejs
tags: [node-weekly, web-frameworks, lts-releases, rate-limiting, authorization]
link: "https://nodeweekly.com/issues/407"
gmail_thread: "17c37b2565526d03"
---

## Summary

The lead piece offers questions to ask when choosing a Node framework rather than naming a winner, and Node 14.18.0 LTS backports features from v15 and v16. The rest is mostly library releases: Passport 0.5, Threads.js 1.7, Restify 8.6, DOCX 7.1, SVGO 2.7 and the Oso authorization system, plus news of PostgreSQL 14 and NodeConf Remote.

## Key takeaways

- Choose a framework by asking about maintenance, community, performance needs and team fit, not by popularity alone.
- Node 14.18.0 LTS is a stability release that backports several features from v15 and v16.
- PostgreSQL 14 shipped; NodeConf Remote 2021 ran October 18-21.
- rate-limiter-flexible limits actions per key with Redis, memory, Mongo, Postgres and other stores, useful against brute-force attacks.
- Threads.js gives one API over Web Workers and Node worker threads.
- Oso provides policy-based authorization with its Polar language and a Node library.

## Links

### Top stories

- [Guidelines for Choosing a Node.js Framework](https://simonplend.com/guidelines-for-choosing-a-node-js-framework/) — Simon Plenderleith lists the questions to ask when comparing framework options. (summary from the issue)
- [awesome-nodejs web frameworks list](https://github.com/sindresorhus/awesome-nodejs#web-frameworks) — The curated list of Node web frameworks referenced by the article. (summary from the issue)
- [Node v14.18.0 (LTS) Released](https://nodejs.org/en/blog/release/v14.18.0/) — Stability-focused LTS release backporting features from v15 and v16. (summary from the issue)
- [Passport 0.5](http://www.passportjs.org/) — Long-standing authentication middleware for Express with hundreds of strategy packages. (summary from the issue)
- [Passport GitHub repo](https://github.com/jaredhanson/passport) — Source code for Passport. (summary from the issue)

### Quick bits

- [NodeConf Remote 2021](https://www.nodeconfremote.com/) — The online conference running October 18-21, with tickets and speakers listed. (summary from the issue)
- [PostgreSQL 14 Released](https://www.postgresql.org/about/news/postgresql-14-released-2318/) — Announcement of PostgreSQL 14. (summary from the issue)

### More

- [NVM for Windows 1.1.8](https://github.com/coreybutler/nvm-windows) — Adds Windows support for using Corepack with NVM while a successor is built. (summary from the issue)
- [NVM for Windows successor discussion](https://github.com/coreybutler/nvm-windows/discussions/565) — The discussion about the planned replacement for NVM for Windows. (summary from the issue)
- [Node.js Ecommerce: How To Build a Shopping App with ButterCMS](https://buttercms.com/blog/nodejs-ecommerce-how-to-build-a-shopping-app-with-buttercms) — Tutorial for a shopping app built with Node and ButterCMS. (summary from the issue)

### Code and tools

- [Threads.js 1.7](https://threads.js.org/) — Unifies Web Workers and Node worker threads so the same code runs in Node, browsers and Electron. (summary from the issue)
- [Threads.js GitHub repo](https://github.com/andywer/threads.js) — Source for Threads.js. (summary from the issue)
- [Restify 8.6.0](https://github.com/restify/node-restify/releases/tag/v8.6.0) — Release notes for the mature, rarely updated REST API framework. (summary from the issue)
- [DOCX 7.1](https://docx.js.org/) — Declarative API for generating Word .docx files in Node and the browser. (summary from the issue)
- [DOCX GitHub repo](https://github.com/dolanmiu/docx) — Source for the DOCX library. (summary from the issue)
- [DOCX CodePen demo](https://codepen.io/dolanmiu/pen/RwNeObg) — An interactive demo of DOCX in the browser. (summary from the issue)
- [DOCX examples](https://github.com/dolanmiu/docx/tree/master/demo) — Example scripts for generating documents. (summary from the issue)
- [node-rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Limits actions by key with many storage backends to protect against brute force. (summary from the issue)
- [SVGO 2.7.0 release](https://github.com/svg/svgo/releases/tag/v2.7.0) — The Node SVG optimiser adds ES module support. (summary from the issue)
- [Oso](https://www.npmjs.com/package/oso) — Authorization system using the Polar policy language, written in Rust with a Node library. (summary from the issue)
- [dprint-node](https://github.com/devongovett/dprint-node) — Node API for the dprint TypeScript and JavaScript formatter. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.18.0 LTS backports v15 and v16 features. · area: runtime
- [passport](https://github.com/jaredhanson/passport) — Authentication middleware; 0.5. · area: security
- [PostgreSQL](https://www.postgresql.org/about/news/postgresql-14-released-2318/) — Relational database; version 14 released. · area: databases-orms
- [nvm-windows](https://github.com/coreybutler/nvm-windows) — Node version manager for Windows; 1.1.8. · area: devops-infra
- [threads](https://github.com/andywer/threads.js) — Threads.js worker abstraction; 1.7. · area: runtime
- [restify](https://github.com/restify/node-restify) — REST API framework; 8.6.0. · area: web-frameworks
- [docx](https://github.com/dolanmiu/docx) — Word document generation; 7.1. · area: utilities
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Rate limiting by key with many stores. · area: security
- [svgo](https://github.com/svg/svgo) — SVG optimiser; 2.7 adds ESM. · area: build-tooling
- [oso](https://www.npmjs.com/package/oso) — Policy-based authorization. · area: security
- [dprint-node](https://github.com/devongovett/dprint-node) — Node API for the dprint formatter. · area: build-tooling

## Worth learning next

- Rate limiting and brute-force protection patterns for login endpoints.
- Policy-based authorization models (RBAC and ReBAC) for APIs.
- Criteria for comparing Express, Fastify, Koa and Nest for a new service.

## Source

- Issue on the web: https://nodeweekly.com/issues/407
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c37b2565526d03)
