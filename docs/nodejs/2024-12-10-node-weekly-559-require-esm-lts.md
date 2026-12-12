---
title: "Node Weekly #559: require(esm) makes it to LTS"
source: "Node Weekly"
date: 2024-12-10
topic: nodejs
tags: [node-weekly, esm, require-esm, lts, corepack, undici]
link: "https://nodeweekly.com/issues/559"
gmail_thread: "193b195547f6ffe4"
---

## Summary

Node v22.12.0 is the first LTS release where `require()` can load native ES modules without a flag, though the feature is still experimental and the project wants feedback. With the year winding down, the issue also digs up overlooked items: a primer on Corepack, semantic search with pgvector, Drizzle migrations, scheduled screenshots with Playwright, building an `npm create` package and a video tour of V8's source. Tools include wasm-vips, Undici 7.1 with stable HTTP/2, tldts, a coarse geocoder and node-qrcode.

## Key takeaways

- `require(esm)` is on by default in Node 22.12.0 LTS, so CommonJS code can load ES modules directly; it is still experimental.
- Corepack, which manages package manager versions, is still experimental and has been the subject of debate about unbundling npm.
- Semantic search with vector embeddings in Postgres (pgvector) can be combined with ordinary filters from JavaScript.
- wasm-vips brings libvips image processing to Node, Deno and browsers as WebAssembly, an alternative to Sharp.
- Undici 7.1.0 marks HTTP/2 support as stable.
- React 19 shipped, and the Fastify 4.x line got 4.29 while 5.1 is current.

## Links

- [Node.js Delivers First LTS with `require(esm)` Enabled](https://socket.dev/blog/node-js-delivers-first-lts-with-require-esm-enabled) — Node 22.12.0 LTS loads native ES modules via `require()` without a flag; still experimental and open to feedback. (summary from the issue)
- [Node v22.12.0 (LTS)](https://nodejs.org/en/blog/release/v22.12.0) — The release notes for the LTS release. (summary from the issue)
- [require(esm) is now enabled by default](https://nodejs.org/en/blog/release/v22.12.0#requireesm-is-now-enabled-by-default) — The release note section that asks users for feedback and bug reports. (summary from the issue)
- [Node's Corepack: Version Control for Package Managers](https://www.trevorlasn.com/blog/corepack-nodejs) — A short introduction to Corepack, an often misunderstood and still experimental part of Node. (summary from the issue)
- [Node community debates enabling Corepack and unbundling npm](https://socket.dev/blog/node-community-debates-enabling-corepack-unbundling-npm) — Background on why Corepack is contentious. (summary from the issue)
- [Corepack docs](https://nodejs.org/api/corepack.html) — Node's documentation for Corepack. (summary from the issue)

### In brief

- [Deno and Advent of Code 2024](https://deno.com/blog/advent-of-code-2024) — Deno is giving out stickers for completing a number of Advent of Code days. (summary from the issue)
- [Advent of Code](https://adventofcode.com/) — The annual daily programming puzzle event. (summary from the issue)
- [Douglas Crockford is Not Your Dad](https://douglascrockfordisnotyourdad.technomancy.us/) — A tongue-in-cheek page about Crockford's stance on comments in JSON. (summary from the issue)
- [React 19](https://react.dev/blog/2024/12/05/react-19) — React 19 has been released. (summary from the issue)
- [React Status](https://react.statuscode.com/) — The sister newsletter covering React 19 in more depth. (summary from the issue)

### Articles

- [Implementing Filtered Semantic Search Using `pgvector` and JS](https://www.timescale.com/blog/implementing-filtered-semantic-search-using-pgvector-and-javascript-2/) — Timescale on meaning-based search with vector embeddings in Postgres from JavaScript. (summary from the issue)
- [An Introduction to Database Migrations with Drizzle ORM](https://frontendmasters.com/blog/drizzle-database-migrations/) — Adam Rackis on managing schema migrations with Drizzle. (summary from the issue)
- [Taking Regular Screenshots of My Website](https://alexwlchan.net/2024/scheduled-screenshots/) — A robust setup for scheduled screenshots using Playwright and GitHub Actions. (summary from the issue)
- [Building Your Own `npm create` Package](https://www.alexchantastic.com/building-an-npm-create-package) — How to build the scaffolding packages used by `npm create`. (summary from the issue)
- [I Like Makefiles](https://switowski.com/blog/i-like-makefiles/) — Using Makefiles to organize each project's shell commands. (summary from the issue)
- [Requesting Camera and Microphone Permissions in an Electron App](https://www.bigbinary.com/blog/request-camera-micophone-permission-electron) — BigBinary on media permissions in Electron. (summary from the issue)
- [The V8 JavaScript Engine: Let's Read The Code](https://www.youtube.com/watch?v=0L8_QgI07BM) — A video walkthrough of V8's source code. (summary from the issue)

### Code and tools

- [wasm-vips](https://github.com/kleisauke/wasm-vips) — The libvips image processing library compiled to WebAssembly for Node, Deno and browsers. (summary from the issue)
- [libvips](https://www.libvips.org/) — The fast C image processing library behind it. (summary from the issue)
- [Sharp](https://www.npmjs.com/package/sharp) — The popular Node binding for libvips it is an alternative to. (summary from the issue)
- [wasm-vips playground](https://wasm-vips.kleisauke.nl/playground/) — An online demo. (summary from the issue)
- [Undici v7.1.0](https://github.com/nodejs/undici/releases/tag/v7.1.0) — HTTP/2 support in Node's HTTP client is now stable. (summary from the issue)
- [Undici v7 is here](https://blog.platformatic.dev/undici-v7-is-here) — Last week's coverage of the v7 major release. (summary from the issue)
- [Undici HTTP/2 discussion](https://github.com/nodejs/undici/pull/3814) — The pull request discussion on stabilizing HTTP/2. (summary from the issue)
- [Undici Client docs on HTTP/2](https://github.com/nodejs/undici/blob/main/docs/docs/api/Client.md?plain=1#L35) — Notes on HTTP/2 support in the docs. (summary from the issue)
- [tldts](https://github.com/remusao/tldts#readme) — Fast extraction of hostnames, domains and public suffixes from URLs, with Unicode support and types. (summary from the issue)
- [Pelias Placeholder 4.0](https://github.com/pelias/placeholder) — A stand-alone coarse geocoder converting place names to coordinates and back. (summary from the issue)
- [Pelias Placeholder demo](https://placeholder.demo.geocode.earth/demo/#eng) — An online demo of the geocoder. (summary from the issue)
- [node-qrcode](https://github.com/soldair/node-qrcode) — Generate QR codes in Node. (summary from the issue)

### Releases

- [Fastify 4.29](https://github.com/fastify/fastify) — An update to the 4.x line of the web framework. (summary from the issue)
- [Fastify v5.1](https://github.com/fastify/fastify/releases/tag/v5.1.0) — The current major version. (summary from the issue)
- [better-sqlite3 11.7](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node and Electron, now on SQLite 3.47.2. (summary from the issue)
- [SQLite 3.47.2 release log](https://www.sqlite.org/releaselog/3_47_2.html) — Changes in the bundled SQLite. (summary from the issue)
- [ExpressoTS 3.0](https://expresso-ts.com/) — TypeScript framework for server-side apps. (summary from the issue)
- [Piscina 4.8](https://github.com/piscinajs/piscina) — Worker thread pool. (summary from the issue)
- [pnpm 9.15](https://github.com/pnpm/pnpm/releases/tag/v9.15.0) — Efficient alternative package manager. (summary from the issue)
- [node-cron 3.3](https://github.com/kelektiv/node-cron/releases/tag/v3.3.0) — Runs functions or commands on a schedule. (summary from the issue)
- [AlaSQL.js 4.6](https://github.com/AlaSQL/alasql) — Isomorphic JavaScript SQL database. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.12.0) — Runtime; 22.12.0 LTS enables require(esm) by default. · area: runtime
- [Corepack](https://nodejs.org/api/corepack.html) — Node's experimental package manager manager. · area: build-tooling
- [react](https://react.dev/blog/2024/12/05/react-19) — UI library; 19 released. · area: frontend-ui
- [drizzle-orm](https://frontendmasters.com/blog/drizzle-database-migrations/) — TypeScript ORM with migrations. · area: databases-orms
- [wasm-vips](https://github.com/kleisauke/wasm-vips) — libvips as WebAssembly. · area: utilities
- [sharp](https://www.npmjs.com/package/sharp) — Image processing via libvips. · area: utilities
- [undici](https://github.com/nodejs/undici/releases/tag/v7.1.0) — HTTP client; 7.1.0 makes HTTP/2 stable. · area: http-networking
- [tldts](https://github.com/remusao/tldts#readme) — URL domain and suffix parsing. · area: utilities
- [pelias/placeholder](https://github.com/pelias/placeholder) — Coarse geocoder; 4.0. · area: utilities
- [qrcode](https://github.com/soldair/node-qrcode) — QR code generator. · area: utilities
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.29 released, 5.1 current. · area: web-frameworks
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 11.7 uses SQLite 3.47.2. · area: databases-orms
- [ExpressoTS](https://expresso-ts.com/) — TypeScript server framework; 3.0 released. · area: web-frameworks
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.8 released. · area: runtime
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.15.0) — Package manager; 9.15 released. · area: build-tooling
- [cron](https://github.com/kelektiv/node-cron/releases/tag/v3.3.0) — Scheduled jobs; 3.3 released. · area: utilities
- [alasql](https://github.com/AlaSQL/alasql) — In-memory SQL database; 4.6 released. · area: databases-orms

## Worth learning next

- What require(esm) means for dual CJS/ESM packages and when a library can drop its CommonJS build.
- Filtered vector search in Postgres with pgvector and hybrid keyword plus semantic ranking.
- Image processing pipelines with libvips, via Sharp or wasm-vips.

## Source

- Issue on the web: https://nodeweekly.com/issues/559
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/193b195547f6ffe4)
