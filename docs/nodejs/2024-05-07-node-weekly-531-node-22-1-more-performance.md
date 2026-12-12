---
title: "Node Weekly #531: Node 22.1, now with even more performance"
source: "Node Weekly"
date: 2024-05-07
topic: nodejs
tags: [node-weekly, nodejs-releases, version-managers, express, authentication, bun]
link: "https://nodeweekly.com/issues/531"
gmail_thread: "18f538ffb6cb3a11"
---

## Summary

A comparison of five Node version managers (nvm, n, fnm, Volta and pnpm) leads, followed by Node 22.1.0, which adds an optional on-disk code cache to speed up compilation. Express 5.0 is close to a final release with 5.0.0-beta.3 installable, Liran Tal covers poor authentication patterns in Express tutorials, and there are articles on when to pick Bun, auto-generated podcast show notes with Whisper.cpp, and Playwright monitoring, plus DerbyJS 4 and node-mlx.

## Key takeaways

- nvm, n, fnm, Volta and pnpm can all manage Node versions; the comparison helps pick one by speed and workflow.
- Node 22.1.0 can store V8's compiled code cache on disk, speeding up later startups.
- Express 5.0 is in its final push and `express@5.0.0-beta.3` can be installed today.
- Many Express auth tutorials use weak patterns; build auth deliberately or use a proven library.
- The Node.js Next 10 survey was open for community input.
- node-oracledb 6.5 supports vector search in Oracle Database 23ai.
- Pechkin handles async file uploads on top of Busboy with async/await and iterators.

## Links

- [Five Node Version Managers Compared](https://pavel-romanov.com/5-node-version-managers-compared-which-is-right-for-you) — Pavel Romanov compares nvm, n, fnm, Volta and pnpm. (summary from the issue)
- [nvm](https://github.com/nvm-sh/nvm) — The classic Node version manager. (summary from the issue)
- [pnpm](https://pnpm.io/) — pnpm, which can also manage Node versions. (summary from the issue)
- [Node v22.1.0 (Current) Released](https://nodejs.org/en/blog/release/v22.1.0) — Adds an optional on-disk code cache using V8 caching. (summary from the issue)
- [Code caching for JavaScript developers](https://v8.dev/blog/code-caching-for-devs) — V8's explanation of how code caching works. (summary from the issue)
- [Node PR #52535](https://github.com/nodejs/node/pull/52535) — The pull request adding the on-disk compile cache. (summary from the issue)
- [Exploring What's New in Node 22](https://www.youtube.com/watch?v=eZfLkVDJPTg) — Long video walkthrough of Node 22 and 22.1 with Matteo Collina. (summary from the issue)

### In brief

- [Node.js Next 10 survey](https://linuxfoundation.surveymonkey.com/r/nodenext10survey24) — Community survey on Node's priorities for the next decade. (summary from the issue)
- [VPS showdown April 2024](https://joshtronic.com/2024/05/05/vps-showdown-april-2024-digitalocean-linode-vultr/) — Josh Sherman benchmarks DigitalOcean, Linode and Vultr with Ubuntu 24.04. (summary from the issue)

### Express

- [A Last Push Towards Express 5.0](https://github.com/expressjs/discussions/issues/233) — Express 5.0 nears a final release. (summary from the issue)
- [express 5.0.0-beta.3 on npm](https://www.npmjs.com/package/express/v/5.0.0-beta.3) — The installable Express 5 beta. (summary from the issue)
- [Express future discussion](https://github.com/expressjs/discussions/issues/160) — The earlier discussion about Express's direction. (summary from the issue)
- [Poor Express Authentication Patterns and How to Avoid Them](https://www.lirantal.com/blog/poor-express-authentication-patterns-nodejs) — Liran Tal on weak auth patterns in tutorials and what to do instead. (summary from the issue)

### Articles

- [When to Use Bun Instead of Node.js](https://blog.appsignal.com/2024/05/01/when-to-use-bun-instead-of-nodejs.html) — Guidance on when Bun is the better choice. (summary from the issue)
- [Autogenerating podcast show notes with yt-dlp, Whisper.cpp and Node](https://ajcwebdev.com/autogen-shownotes/) — Pipeline that downloads, transcribes and summarises podcasts. (summary from the issue)
- [Using Vite to rebuild local dependencies in an npm workspace](https://prosopo.io/articles/using-vite-to-rebuild-local-dependencies-in-an-npm-workspace/) — Rebuilding local workspace packages with Vite. (summary from the issue)
- [How to monitor third-party resources that impact UX with Playwright](https://www.checklyhq.com/blog/how-playwright-can-monitor-third-party-resources/) — Using Playwright to watch third-party scripts and assets. (summary from the issue)
- [Should Node.js be built with ClangCL under Windows?](https://lemire.me/blog/2024/05/02/should-node-js-be-built-with-clangcl-under-windows/) — Daniel Lemire compares compilers for Windows builds of Node. (summary from the issue)

### Code and tools

- [DerbyJS 4.0](https://derbyjs.com/) — Mature MVC framework suited to realtime collaborative apps. (summary from the issue)
- [DerbyJS on GitHub](https://github.com/derbyjs/derby) — Source repository. (summary from the issue)
- [Pechkin](https://github.com/rafasofizada/pechkin) — Async file upload handling built on Busboy. (summary from the issue)
- [busboy](https://www.npmjs.com/package/busboy) — The multipart parser Pechkin builds on. (summary from the issue)
- [node-mlx](https://github.com/frost-beta/node-mlx) — Node machine learning framework based on Apple's MLX, with CPU support on x86-64. (summary from the issue)
- [MLX](https://github.com/ml-explore/mlx) — Apple's array framework for machine learning. (summary from the issue)
- [llama3.js](https://github.com/frost-beta/llama3.js) — Demo running Llama 3 with node-mlx. (summary from the issue)
- [node-screenshots](https://github.com/nashaofu/node-screenshots) — Native screenshot library for Windows, macOS and Linux. (summary from the issue)

### Releases

- [node-oracledb 6.5](https://medium.com/@sharad-chandran/node-oracledb-6-5-now-supports-the-new-vector-search-capabilities-of-oracle-database-23ai-2a504d2fb279) — Oracle driver adds vector search for Database 23ai. (summary from the issue)
- [pure-http 4.0](https://github.com/htdangkhoa/pure-http) — Minimal dependency-free web framework. (summary from the issue)
- [cat-names 4.0](https://github.com/sindresorhus/cat-names) — Generates cat names. (summary from the issue)
- [js-bson 6.7](https://github.com/mongodb/js-bson/releases/tag/v6.7.0) — BSON parser release. (summary from the issue)
- [AdonisJS 6.9](https://adonisjs.com/) — TypeScript-first backend framework. (summary from the issue)
- [electron-serve 2.0](https://github.com/sindresorhus/electron-serve) — Static file serving for Electron apps. (summary from the issue)
- [electron-timber 1.0](https://github.com/sindresorhus/electron-timber) — Pretty logger for Electron. (summary from the issue)
- [MikroORM 6.2.5](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM. (summary from the issue)
- [Bree 9.2.3](https://github.com/breejs/bree) — Job scheduler. (summary from the issue)

## Packages and tools

- [nvm](https://github.com/nvm-sh/nvm) — Node version manager. · area: devops-infra
- [n](https://www.npmjs.com/package/n) — Node version manager compared in the article. · area: devops-infra
- [pnpm](https://pnpm.io/) — Package manager that can also manage Node versions. · area: build-tooling
- [Node.js](https://nodejs.org/en/blog/release/v22.1.0) — Runtime; 22.1.0 adds an on-disk compile cache. · area: runtime
- [express](https://www.npmjs.com/package/express/v/5.0.0-beta.3) — Web framework; 5.0.0-beta.3 ahead of 5.0 final. · area: web-frameworks
- [vite](https://www.npmjs.com/package/vite) — Build tool used to rebuild workspace packages. · area: build-tooling
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation used for monitoring. · area: testing
- [derby](https://github.com/derbyjs/derby) — Realtime MVC framework; 4.0 released. · area: web-frameworks
- [pechkin](https://github.com/rafasofizada/pechkin) — Async file uploads on Busboy. · area: http-networking
- [busboy](https://www.npmjs.com/package/busboy) — Streaming multipart form parser. · area: http-networking
- [node-mlx](https://github.com/frost-beta/node-mlx) — ML framework for Node based on MLX. · area: ai-llm
- [node-screenshots](https://github.com/nashaofu/node-screenshots) — Native screenshots. · area: utilities
- [oracledb](https://medium.com/@sharad-chandran/node-oracledb-6-5-now-supports-the-new-vector-search-capabilities-of-oracle-database-23ai-2a504d2fb279) — Oracle driver; 6.5 adds vector search. · area: databases-orms
- [pure-http](https://github.com/htdangkhoa/pure-http) — Minimal web framework; 4.0 released. · area: web-frameworks
- [cat-names](https://github.com/sindresorhus/cat-names) — Cat name generator; 4.0 released. · area: utilities
- [bson](https://github.com/mongodb/js-bson/releases/tag/v6.7.0) — BSON parser; 6.7 released. · area: databases-orms
- [AdonisJS](https://adonisjs.com/) — Backend framework; 6.9 released. · area: web-frameworks
- [electron-serve](https://github.com/sindresorhus/electron-serve) — Static files for Electron; 2.0 released. · area: frontend-ui
- [electron-timber](https://github.com/sindresorhus/electron-timber) — Electron logger; 1.0 released. · area: observability
- [mikro-orm](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM; 6.2.5 released. · area: databases-orms
- [bree](https://github.com/breejs/bree) — Job scheduler; 9.2.3 released. · area: messaging-queues

## Worth learning next

- V8 code caching and Node's compile cache for faster CLI and serverless cold starts.
- Secure session and token auth patterns for Express apps.
- What changes in Express 5 (async error handling, path matching) before upgrading.

## Source

- Issue on the web: https://nodeweekly.com/issues/531
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18f538ffb6cb3a11)
