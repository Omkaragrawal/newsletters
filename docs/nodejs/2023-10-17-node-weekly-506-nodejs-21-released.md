---
title: "Node Weekly #506: Node.js 21 released"
source: "Node Weekly"
date: 2023-10-17
topic: nodejs
tags: [node-weekly, nodejs-releases, event-loop, performance, llm, security-releases]
link: "https://nodeweekly.com/issues/506"
gmail_thread: "18b3ee28a4503d61"
---

## Summary

Node.js 21 became the new Current release line, with Node 20 about to become Active LTS and security fixes in 20.8.1 and 18.18.2 shipping first. The issue also links the Node guide on not blocking the event loop, Marvin Hagemeister on how barrel files slow down tooling, a PDF chat app built with OpenAI and ModelFusion, the Node mascot contest, and tools like PureImage, eslint-plugin-regexp and Cronicle, plus Electron 27 and a release roundup.

## Key takeaways

- Node 21 is the new Current line; Node 20 is moving to Active LTS.
- Node 20.8.1 and 18.18.2 were security releases shipped ahead of Node 21.
- Barrel files (index files that re-export everything) can badly slow test runners and import-cycle checks.
- Keep CPU-heavy work off the event loop and the libuv worker pool to stay fast and resist denial-of-service.
- Electron 27 ships Chromium 118, Node 18.17.1 and V8 11.8 and drops macOS 10.13 and 10.14.
- better-sqlite3 9.0 is a major release only because it drops Node 16 support.

## Links

- [Node.js 21 Now Available](https://openjsf.org/announcement/2023/10/17/node-js-21-available-now/) — OpenJS announces Node 21 as Current, Node 20 heading to LTS, and the 20.8.1 and 18.18.2 security releases (summary from the issue)
- [Node.js mascot design contest](https://twitter.com/nodejs/status/1713984983566610540) — The Node project opens a mascot design contest with entries due November 6 (summary from the issue)
- [Don't Block the Event Loop (or the Worker Pool)](https://nodejs.org/en/docs/guides/dont-block-the-event-loop) — Node.js guide on keeping apps fast and secure by avoiding blocking work (summary from the issue)
- [Speeding Up the JS Ecosystem: The Barrel File Debacle](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-7/) — Marvin Hagemeister shows how re-export barrel files slow test runners and import-cycle tools (summary from the issue)
- [Building a PDF Chat with Node, OpenAI and ModelFusion](https://modelfusion.dev/blog/pdf-chat-nodejs) — Lars Grammel builds an LLM chat over PDF content using PDF.js, tokenization and a chat loop (summary from the issue)
- [Organizing Multiple Git Identities](https://garrit.xyz/posts/2023-10-13-organizing-multiple-git-identities) — Garrit Franke's setup for keeping work and personal Git identities apart (summary from the issue)

### Code and tools

- [PureImage](https://github.com/joshmarinacci/node-pureimage) — Dependency-free 2D canvas for Node that exports PNG or JPEG, an alternative to Cairo-based node-canvas (summary from the issue)
- [eslint-plugin-regexp](https://github.com/ota-meshi/eslint-plugin-regexp) — ESLint plugin that catches regex mistakes, with an online playground; 2.0 released (summary from the issue)
- [Cronicle](https://github.com/jhuckaby/Cronicle) — Node task scheduler and runner with a web UI, a fancier cron replacement (summary from the issue)
- [Awesome SaaS Boilerplates](https://github.com/smirnov-am/awesome-saas-boilerplates) — Curated list of SaaS starter apps across stacks, many Node-based (summary from the issue)

### Releases

- [Electron 27](https://www.electronjs.org/blog/electron-27-0) — Brings Chromium 118, Node 18.17.1 and V8 11.8 and drops older macOS versions (summary from the issue)
- [Tumblr.js](https://github.com/tumblr/tumblr.js) — Official Tumblr client library, revived with 4.0 (summary from the issue)
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node; 9.0 drops Node 16 support (summary from the issue)
- [Postgres.js](https://github.com/porsager/postgres) — Full-featured Postgres client for Node, Deno, Bun and Cloudflare; 3.4 released (summary from the issue)
- [AdminJS](https://github.com/SoftwareBrothers/adminjs) — Automatic admin interface for Node apps; 7.3 released (summary from the issue)
- [Awilix](https://github.com/jeffijoe/awilix) — Inversion of control container; 8.0 released (summary from the issue)
- [lowdb v6.1.0 release](https://github.com/typicode/lowdb/releases/tag/v6.1.0) — New release of the simple local JSON database (summary from the issue)
- [Commander.js v11.1.0 release](https://github.com/tj/commander.js/releases/tag/v11.1.0) — New release of the popular CLI-building library (summary from the issue)
- [Node-OracleDB 6.2](https://medium.com/@sharad-chandran/node-oracledb-6-2-for-oracle-db-brings-in-improved-soda-support-and-more-81504778f503) — Oracle Database driver release with improved SODA document support (summary from the issue)
- [GraphQL Yoga](https://github.com/dotansimha/graphql-yoga) — Full-featured GraphQL server; 5.0 released (summary from the issue)
- [stark-db](https://github.com/WeWatchWall/stark-db) — SQLite-backed change-tracking database served over HTTP (summary from the issue)

## Packages and tools

- [Node.js](https://openjsf.org/announcement/2023/10/17/node-js-21-available-now/) — Runtime; 21.0 is the new Current, 20.8.1 and 18.18.2 are security releases. · area: runtime
- [modelfusion](https://modelfusion.dev/blog/pdf-chat-nodejs) — Library for AI apps, used to build a PDF chat. · area: ai-llm
- [openai](https://www.npmjs.com/package/openai) — OpenAI SDK used in the PDF chat tutorial. · area: ai-llm
- [pdfjs-dist](https://www.npmjs.com/package/pdfjs-dist) — PDF.js, used to read PDF text. · area: utilities
- [pureimage](https://github.com/joshmarinacci/node-pureimage) — Pure JS 2D canvas. · area: utilities
- [canvas](https://www.npmjs.com/package/canvas) — Cairo-based node-canvas that PureImage replaces. · area: utilities
- [eslint-plugin-regexp](https://github.com/ota-meshi/eslint-plugin-regexp) — Regex lint rules; 2.0 released. · area: build-tooling
- [cronicle](https://github.com/jhuckaby/Cronicle) — Scheduler with web UI. · area: devops-infra
- [electron](https://www.electronjs.org/blog/electron-27-0) — Desktop framework; 27 released. · area: frontend-ui
- [tumblr.js](https://github.com/tumblr/tumblr.js) — Tumblr API client; 4.0 released. · area: http-networking
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite bindings; 9.0 drops Node 16. · area: databases-orms
- [postgres](https://github.com/porsager/postgres) — Postgres.js client; 3.4 released. · area: databases-orms
- [adminjs](https://github.com/SoftwareBrothers/adminjs) — Admin panel; 7.3 released. · area: web-frameworks
- [awilix](https://github.com/jeffijoe/awilix) — IoC container; 8.0 released. · area: utilities
- [lowdb](https://github.com/typicode/lowdb) — Local JSON database; 6.1 released. · area: databases-orms
- [commander](https://github.com/tj/commander.js) — CLI library; 11.1 released. · area: cli-terminal
- [oracledb](https://medium.com/@sharad-chandran/node-oracledb-6-2-for-oracle-db-brings-in-improved-soda-support-and-more-81504778f503) — Oracle driver; 6.2 improves SODA. · area: databases-orms
- [graphql-yoga](https://github.com/dotansimha/graphql-yoga) — GraphQL server; 5.0 released. · area: web-frameworks
- [stark-db](https://github.com/WeWatchWall/stark-db) — Change-tracking SQLite database over HTTP. · area: databases-orms

## Worth learning next

- Audit a project for barrel files and measure test startup with and without them.
- Profile event loop delay in a service with perf_hooks.monitorEventLoopDelay.
- Build a small retrieval-augmented chat over your own documents.

## Source

- Issue on the web: https://nodeweekly.com/issues/506
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18b3ee28a4503d61)
