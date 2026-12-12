---
title: "Node Weekly #482: Node v20 released"
source: "Node Weekly"
date: 2023-04-18
topic: nodejs
tags: [node-weekly, nodejs-releases, npm-security, security, admin-panels]
link: "https://nodeweekly.com/issues/482"
gmail_thread: "1879622dd905efe1"
---

## Summary

Node.js 20 is out with an experimental permission model, V8 11.3, a stable `node:test` runner, Windows ARM64 support and performance work, while Node 18.16.0 LTS backports the Ada URL parser and single executable apps. Security gets space through an OWASP npm cheat sheet and a secure coding book from Liran Tal, alongside the ECMAScript 2023 spec, a Deno vs Node opinion piece and streaming uploads to S3. Tools include AdminJS 7.0, Strong SOAP, the Actio backend framework and releases like pg-boss 9.0 and express-validator 7.

## Key takeaways

- Node 20 adds an experimental permission model (restrict file system, child process and worker access), V8 11.3 and a stable built-in test runner.
- Node 18.16.0 LTS backports the faster Ada URL parser and initial single executable application support.
- ECMAScript 2023 was approved by TC39 and sent to the ECMA General Assembly.
- OWASP's npm security cheat sheet, written by Liran Tal, condenses npm security into ten key practices.
- Streaming uploads straight to S3 avoids buffering whole files in memory or on disk.
- AdminJS 7.0 adds an automatic admin UI to existing Node apps; a migration guide covers upgrading from v6.

## Links

- [Node.js 20 Released](https://nodejs.org/en/blog/announcements/v20-release-announce) — Release announcement covering the experimental permission model, V8 11.3, stable `node:test`, Windows ARM64 and performance gains. (summary from the issue)
- [Node v18.16.0 (LTS) Released](https://nodejs.org/en/blog/release/v18.16.0) — LTS release backporting the Ada URL parser and initial single executable packaging. (summary from the issue)

### In brief

- [Empty brackets in JavaScript regular expressions](https://www.abareplace.com/blog/emptybrackets/) — A look at a JavaScript regex quirk involving empty character classes `[]`. (summary from the issue)
- [ECMAScript 2023 spec](https://tc39.es/ecma262/2023/) — The 2023 edition of the language spec, approved by TC39 and sent for final approval. (summary from the issue)
- [What's new in ECMAScript 2023](https://pawelgrzybek.com/whats-new-in-ecmascript-2023/) — Paweł Grzybek's simpler overview of the new features. (summary from the issue)
- [npm Security Best Practices](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html) — Liran Tal's OWASP cheat sheet covering ten key npm security practices. (summary from the issue)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — The wider collection of OWASP security cheat sheets. (summary from the issue)
- [Node.js Secure Coding](https://www.nodejs-security.com/) — Liran Tal's paid book teaching secure coding through attacks on real vulnerable packages. (summary from the issue)
- [Deno vs. Node: No One is Ready for the Move](https://cult.honeypot.io/reads/deno-vs-node-main-differences/) — Piumi Liyana Gunawardhana argues Node's maturity and user base outweigh Deno's appeal for now. (summary from the issue)
- [How to Stream File Uploads to S3 Object Storage from Node](https://austingil.com/upload-to-s3/) — Austin Gil streams uploaded files straight to S3 from Node. (summary from the issue)

### Code and tools

- [AdminJS 7.0: An Admin Panel for Node Apps](https://adminjs.co/) — An automatic, open source admin interface you can add to an existing app. (summary from the issue)
- [What's new in AdminJS v7](https://docs.adminjs.co/installation/whats-new-in-v7) — The list of changes in version 7. (summary from the issue)
- [AdminJS v7 migration guide](https://docs.adminjs.co/installation/migration-guide-v7) — Steps for upgrading to v7. (summary from the issue)
- [AdminJS screencast](https://www.youtube.com/watch?v=gNCo4idfP0k) — A four-minute video demo of AdminJS. (summary from the issue)
- [Strong SOAP: A SOAP Driver for Node](https://github.com/loopbackio/strong-soap) — LoopBack's rewrite of node-soap for SOAP client and server interoperability. (summary from the issue)
- [Actio: A Framework for Backend Apps](https://github.com/crufters/actio) — A microservice-or-monolith framework with built-in auth, file upload, config and payment services. (summary from the issue)
- [Discord.js V14 Bot](https://github.com/saiteja-madha/discord-js-bot) — A customisable Discord bot with moderation, stats and social features. (summary from the issue)
- [LiQuery](https://github.com/haxtra/liquery) — An experiment adding search-engine-style text queries for searching, tagging, filtering and sorting to SQLite. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; v20 adds a permission model, V8 11.3 and stable node:test, and 18.16.0 backports Ada and SEA. · area: runtime
- [Deno](https://deno.land/) — Alternative runtime compared with Node. · area: runtime
- [AdminJS](https://github.com/SoftwareBrothers/adminjs) — Auto-generated admin panel for Node apps; 7.0 released. · area: web-frameworks
- [strong-soap](https://github.com/loopbackio/strong-soap) — SOAP client and server driver for Node. · area: http-networking
- [Actio](https://github.com/crufters/actio) — Backend framework with built-in auth, uploads, config and payments. · area: web-frameworks
- [discord-js-bot](https://github.com/saiteja-madha/discord-js-bot) — Multipurpose Discord bot built on discord.js v14. · area: utilities
- [LiQuery](https://github.com/haxtra/liquery) — Text-query search and tagging on SQLite. · area: databases-orms
- [graphql-request](https://github.com/jasonkuhrt/graphql-request) — Minimal GraphQL client; 6.0 released. · area: http-networking
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres-backed job queue; 9.0 released. · area: messaging-queues
- [Dynamoose](https://github.com/dynamoose/dynamoose) — Modeling tool for Amazon DynamoDB; 3.2 released. · area: databases-orms
- [x-crawl](https://github.com/coder-hxl/x-crawl) — Multi-purpose crawler library; 5.1 released. · area: utilities
- [express-validator](https://github.com/express-validator/express-validator) — Express validation middleware on validator.js; 7.0.1 released. · area: data-validation
- [validator.js](https://github.com/validatorjs/validator.js) — String validation and sanitization library. · area: data-validation
- [Slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 33.3 released. · area: databases-orms
- [NodeGui](https://github.com/nodegui/nodegui) — Qt 6 native desktop apps from Node; 0.59.1 released. · area: frontend-ui
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.3 released. · area: build-tooling

## Worth learning next

- Node 20's permission model (`--experimental-permission`, `--allow-fs-read`) for locking down services and scripts.
- Streaming request bodies to object storage with backpressure instead of buffering.

## Source

- Issue on the web: https://nodeweekly.com/issues/482
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1879622dd905efe1)
