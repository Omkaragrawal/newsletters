---
title: "Node Weekly #357: A round up of Node ORM and query builder options"
source: "Node Weekly"
date: 2020-09-24
topic: nodejs
tags: [node-weekly, orm, unhandled-rejections, kafka, web-frameworks]
link: "https://nodeweekly.com/issues/357"
gmail_thread: "174c12ab3a7880db"
---

## Summary

Prisma rounds up 11 popular Node ORMs, query builders and database libraries, and Node 15.0's first release candidate appears with a warning that unhandled rejections may soon throw. Node 14.12.0 updates N-API to v7. The issue also covers pretty JSON output, VS Code tips and moving from PM2 to Docker restarts, with tools such as KafkaJS 1.14, hot-shots, ffmpeg.wasm and tinyhttp 0.4.

## Key takeaways

- Common choices for databases in Node include Mongoose, Knex.js, Sequelize, TypeORM and Prisma; Prisma's guide is a useful map but admits bias.
- Node 15 was set to make unhandled promise rejections throw, so handle every rejection explicitly.
- Node 15.0.0-rc.0 was available ahead of the October release.
- Node 14.12.0 has no new features; it updates uvwasi to 0.0.11 and N-API to version 7.
- `JSON.stringify(obj, null, 2)` style arguments make logged JSON readable.
- KafkaJS 1.14 supports Kafka 0.10+; hot-shots sends metrics to StatsD, DogStatsD and Telegraf.

## Links

- [11 Top Node ORMs, Query Builders and Database Libraries in 2020](https://www.prisma.io/dataguide/database-tools/top-nodejs-orms-query-builders-and-database-libraries-in-2020) — Prisma's survey of Node data tools such as Mongoose, Knex.js and Sequelize. (summary from the issue)
- [The Default Behavior of Unhandled Rejections to Change](https://twitter.com/cjihrig/status/1305572693798981646) — Colin Ihrig flags that Node 15 may turn unhandled rejections into thrown exceptions. (summary from the issue)
- [Node 15.0 Release Candidate Zero](https://nodejs.org/download/rc/v15.0.0-rc.0/) — Download directory for the first Node 15 release candidate. (summary from the issue)
- [tinyhttp 0.4](https://tinyhttp.v1rtl.site/) — Lightweight, modular Express-like framework in TypeScript that accepts Express middleware. (summary from the issue)
- [Node v14.12.0 (Current) Released](https://nodejs.org/en/blog/release/v14.12.0/) — Maintenance release updating uvwasi and N-API. (summary from the issue)

### Tutorials and Stories

- [Pretty JSON.stringify() Output in JavaScript](http://thecodebarbarian.com/pretty-json-stringify-output.html) — How to format JSON output for easier logging and debugging. (summary from the issue)
- [VS Code Tips for Power Users](https://www.toptal.com/visual-studio/vscode-tips-power-users) — Techniques for getting more out of Visual Studio Code. (summary from the issue)
- [From PM2 to Docker: Handling Automatic Restarts](https://maximorlov.com/pm2-to-docker-automatic-restarts/) — How to handle automatic process restarts when moving from PM2 to Docker. (summary from the issue)

### Tools, Resources and Libraries

- [Shoulders](https://github.com/mjswensen/shoulders) — Lists open issues on your dependencies; run it with `npx shoulders`. (summary from the issue)
- [KafkaJS 1.14.0](https://github.com/tulios/kafkajs) — Production-ready Apache Kafka client for Node. (summary from the issue)
- [hot-shots](https://github.com/brightcove/hot-shots) — Metrics client for StatsD, DogStatsD and Telegraf, forked from node-statsd. (summary from the issue)
- [ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) — Experimental WebAssembly build of FFmpeg for browsers and Node. (summary from the issue)
- [Graffiti](https://github.com/yamalight/graffiti/) — Minimal GraphQL framework where each file becomes part of the schema. (summary from the issue)
- [react-nil](https://github.com/pmndrs/react-nil) — React "null renderer" for using hooks, Suspense and context without output. (summary from the issue)

## Packages and tools

- [prisma](https://www.npmjs.com/package/prisma) — Database toolkit whose guide compares Node data libraries. · area: databases-orms
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM in the roundup. · area: databases-orms
- [knex](https://www.npmjs.com/package/knex) — SQL query builder in the roundup. · area: databases-orms
- [sequelize](https://www.npmjs.com/package/sequelize) — SQL ORM in the roundup. · area: databases-orms
- [Node.js](https://nodejs.org/) — Runtime; 15.0.0-rc.0 and 14.12.0 (N-API 7). · area: runtime
- [tinyhttp](https://tinyhttp.v1rtl.site/) — Express-like framework; 0.4 released. · area: web-frameworks
- [pm2](https://www.npmjs.com/package/pm2) — Process manager compared with Docker restarts. · area: devops-infra
- [shoulders](https://github.com/mjswensen/shoulders) — Open issues across dependencies. · area: cli-terminal
- [kafkajs](https://github.com/tulios/kafkajs) — Kafka client; 1.14.0 released. · area: messaging-queues
- [hot-shots](https://github.com/brightcove/hot-shots) — StatsD-family metrics client. · area: observability
- [ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) — FFmpeg in WebAssembly. · area: utilities
- [graffiti](https://github.com/yamalight/graffiti/) — File-system based GraphQL framework. · area: web-frameworks
- [react-nil](https://github.com/pmndrs/react-nil) — React null renderer. · area: utilities

## Worth learning next

- ORM versus query builder versus raw driver trade-offs for Postgres in Node.
- Kafka consumer groups and offset management with KafkaJS.

## Source

- Issue on the web: https://nodeweekly.com/issues/357
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/174c12ab3a7880db)
