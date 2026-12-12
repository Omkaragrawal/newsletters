---
title: "Node Weekly #523: A new (small) Express.js release appears"
source: "Node Weekly"
date: 2024-03-05
topic: nodejs
tags: [node-weekly, express, jsr, package-registries, orm, webassembly]
link: "https://nodeweekly.com/issues/523"
gmail_thread: "18e0f4e2a34a3126"
---

## Summary

Deno launched JSR, a TypeScript-first, ESM-only registry that Node projects can use via `npx jsr`, and Express shipped 4.18.3, its first release in over sixteen months. The issue also covers OpenJS work on standardising package metadata, Jco 1.0 for WebAssembly components, recent V8 improvements in Node, a Rust-based better-sqlite3-compatible package from Turso, Drizzle ORM, and PGlite, Postgres compiled to WebAssembly.

## Key takeaways

- JSR is a new registry for TypeScript-first ESM packages; Node users install from it with `npx jsr`.
- Express 4.18.3 is only a patch release, but it signals renewed maintenance after a long gap.
- The OpenJS Foundation wants to standardise `package.json` and improve metadata interoperability across tools.
- Jco 1.0 is a native JavaScript WebAssembly toolchain for running WASM components in Node.
- PGlite runs Postgres as a TypeScript library in Node or browsers at under 4 MB gzipped.
- yoctocolors 2.0 is a smaller, faster alternative to Chalk for terminal colours.
- MongoDB Node driver 6.4, Bun 1.0.30 (more Node compatibility), node-addon-api 8.0 and Undici 6.7 shipped.

## Links

- [Deno Introduces JSR: A New JavaScript Registry](https://deno.com/blog/jsr_open_beta) — Announcement of JSR's open beta: a TypeScript-first, ESM-only registry usable from Node. (summary from the issue)
- [Express.js 4.18.3](https://github.com/expressjs/express/releases/tag/4.18.3) — First Express release in over sixteen months, a small patch update. (summary from the issue)
- [Express.js future discussion](https://github.com/expressjs/discussions/issues/160) — The discussion about Express's direction that preceded the release. (summary from the issue)

### In brief

- [OpenJS effort to improve interoperability of package metadata](https://socket.dev/blog/openjs-improve-interoperability-of-javascript-package-metadata) — The OpenJS Foundation's new push to standardise `package.json`. (summary from the issue)
- [Zoltan Kochan's proposal on package managers and Corepack](https://twitter.com/ZoltanKochan/status/1764797867015688336) — pnpm's maintainer half-jokingly suggests a drastic fix for the Corepack situation. (summary from the issue)
- [Jco 1.0](https://bytecodealliance.org/articles/jco-1.0) — The Bytecode Alliance releases a JavaScript WebAssembly toolchain and runtime for WASM components in Node. (summary from the issue)

### Articles and videos

- [A Look at Eight Top Recent V8 in Node Updates](https://blog.appsignal.com/2024/02/28/top-8-recent-v8-in-node-updates.html) — Antonello Zanini gives a high-level tour of recent V8 improvements that reach Node. (summary from the issue)
- [Building a better-sqlite3-compatible JavaScript package with Rust](https://blog.turso.tech/building-a-better-sqlite3-compatible-javascript-package-with-rust-a388cee9) — Turso describes a Rust package compatible with better-sqlite3, built on its libSQL fork. (summary from the issue)
- [better-sqlite3](https://www.npmjs.com/package/better-sqlite3) — The SQLite library whose API Turso's package mirrors. (summary from the issue)
- [libSQL](https://turso.tech/libsql) — Turso's fork of SQLite. (summary from the issue)
- [Drizzle ORM Explained in 100 Seconds](https://www.youtube.com/watch?v=i_mAHOhpBSA) — Short Fireship video on the Drizzle TypeScript ORM. (summary from the issue)
- [Drizzle ORM](https://orm.drizzle.team/) — Drizzle's homepage. (summary from the issue)
- [Drizzle crash course](https://www.youtube.com/watch?v=hIYNOiZXQ7Y) — A 13-minute crash course on Drizzle. (summary from the issue)
- [Choosing the Right Node.js Package Manager in 2024](https://nodesource.com/blog/nodejs-package-manager-comparative-guide-2024) — NodeSource compares Node package managers. (summary from the issue)

### Code and tools

- [PGlite](https://github.com/electric-sql/pglite) — Postgres compiled to WebAssembly as a TypeScript library for Node and browsers. (summary from the issue)
- [yoctocolors 2.0](https://github.com/sindresorhus/yoctocolors) — Tiny, fast terminal colouring package. (summary from the issue)
- [Chalk](https://github.com/chalk/chalk) — The popular terminal colour library yoctocolors is compared with. (summary from the issue)
- [yoctocolors source](https://github.com/sindresorhus/yoctocolors/blob/main/index.js) — The whole library in one short file. (summary from the issue)

### Releases

- [MongoDB Node.js Driver 6.4](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.4.0) — Official MongoDB driver release, with detailed notes. (summary from the issue)
- [Bun 1.0.30](https://bun.sh/blog/bun-v1.0.30) — Bun release with more Node.js compatibility. (summary from the issue)
- [esno 4.7](https://github.com/antfu/esno) — tsx-like TypeScript runner with CJS/ESM detection and caching. (summary from the issue)
- [express-rate-limit 7.2](https://github.com/express-rate-limit/express-rate-limit) — Basic rate limiting middleware. (summary from the issue)
- [AdminJS 7.7](https://github.com/SoftwareBrothers/adminjs) — Automatic admin interface for Node apps. (summary from the issue)
- [NVM Desktop 3.2](https://github.com/1111mp/nvm-desktop/releases/tag/v3.2.0) — Desktop UI for managing Node versions. (summary from the issue)
- [node-addon-api 8.0](https://github.com/nodejs/node-addon-api) — C++ wrapper for Node-API. (summary from the issue)
- [Piscina 4.4](https://github.com/piscinajs/piscina) — Worker thread pool. (summary from the issue)
- [Archiver 7.0](https://github.com/archiverjs/node-archiver) — Streaming archive generation. (summary from the issue)
- [Undici 6.7](https://github.com/nodejs/undici/releases/tag/v6.7.0) — Node's HTTP/1.1 client release. (summary from the issue)

## Packages and tools

- [JSR](https://deno.com/blog/jsr_open_beta) — TypeScript-first ESM registry, usable from Node via npx jsr. · area: build-tooling
- [express](https://github.com/expressjs/express/releases/tag/4.18.3) — Web framework; 4.18.3 is its first release in 16 months. · area: web-frameworks
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager whose author weighed in on Corepack. · area: build-tooling
- [jco](https://bytecodealliance.org/articles/jco-1.0) — WebAssembly component toolchain for JavaScript; 1.0 released. · area: build-tooling
- [libSQL](https://turso.tech/libsql) — Turso's SQLite fork with a better-sqlite3-compatible Rust package. · area: databases-orms
- [better-sqlite3](https://www.npmjs.com/package/better-sqlite3) — Synchronous SQLite library for Node. · area: databases-orms
- [drizzle-orm](https://orm.drizzle.team/) — TypeScript ORM for many JS platforms. · area: databases-orms
- [PGlite](https://github.com/electric-sql/pglite) — Postgres in WebAssembly for Node and browsers. · area: databases-orms
- [yoctocolors](https://github.com/sindresorhus/yoctocolors) — Smallest, fastest terminal colouring; 2.0 released. · area: cli-terminal
- [chalk](https://github.com/chalk/chalk) — Terminal string styling. · area: cli-terminal
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.4.0) — Official MongoDB driver; 6.4 released. · area: databases-orms
- [Bun](https://bun.sh/blog/bun-v1.0.30) — JavaScript runtime; 1.0.30 improves Node compatibility. · area: runtime
- [esno](https://github.com/antfu/esno) — TypeScript runner; 4.7 released. · area: build-tooling
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting middleware; 7.2 released. · area: security
- [adminjs](https://github.com/SoftwareBrothers/adminjs) — Auto-generated admin panel; 7.7 released. · area: frontend-ui
- [nvm-desktop](https://github.com/1111mp/nvm-desktop/releases/tag/v3.2.0) — Desktop Node version manager; 3.2 released. · area: devops-infra
- [node-addon-api](https://github.com/nodejs/node-addon-api) — C++ Node-API wrapper; 8.0 released. · area: runtime
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.4 released. · area: runtime
- [archiver](https://github.com/archiverjs/node-archiver) — Streaming zip/tar archives; 7.0 released. · area: utilities
- [undici](https://github.com/nodejs/undici/releases/tag/v6.7.0) — HTTP/1.1 client; 6.7 released. · area: http-networking

## Worth learning next

- Publishing a TypeScript package to both npm and JSR.
- Running Postgres in-process with PGlite for fast integration tests.
- Drizzle ORM's schema-first approach compared with Prisma and Kysely.

## Source

- Issue on the web: https://nodeweekly.com/issues/523
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18e0f4e2a34a3126)
