---
title: "Node Weekly #636: Node.js 26.7, vlt 1.0, and Shai-Hulud Returns"
source: "Node Weekly"
date: 2026-08-06
topic: nodejs
tags: [node-weekly, nodejs-releases, supply-chain-security, package-managers, redis, debugging]
link: "https://nodeweekly.com/issues/636"
gmail_thread: "19fd7d059acfb614"
---

## Summary

Node 26.7 follows 26.6 by two days with coverage for untested files and FFI/SQLite crash fixes, while 24.19.0 LTS brings text imports and new TCP keepalive options. The Shai-Hulud worm returns through a fake `keyv` 6.0 and reaches over 400 packages, and vlt 1.0 arrives as an npm alternative with CSS-like dependency queries. Node core is gaining a Web Worker API proposal and ZIP support in `node:zlib`, and ioredis 6.0 is the client's first major in four years.

## Key takeaways

- Node 26.7 reports coverage for files no test touches and fixes FFI and SQLite crashes; Node 24.19.0 LTS adds text imports, buffer reuse in `fs.readFile()` and TCP keepalive options.
- Shai-Hulud spread via a fake `keyv` 6.0 release to 400+ packages and relied on install scripts, which npm 12 and pnpm now block by default.
- vlt 1.0's `vlt query` filters the dependency graph with CSS-like selectors, and vlt also offers hosted private registries.
- body-parser has a DoS fix; `net.BlockList` gets new methods and is faster.
- ioredis 6.0 adds RESP3 and Redis 8.10 features; Hono 4.13 supports the HTTP QUERY method.
- Mongoose 9.9 ships major performance gains, and Node core has proposals for a Web Worker API and ZIP archives in `node:zlib`.

## Links

### Featured

- [Node.js 26.7.0 (Current) Released](https://nodejs.org/en/blog/release/v26.7.0) — Antoine du Hamel's notes: coverage for untested files, FFI and SQLite crash fixes, and Perfetto tracing in custom builds. (summary from the issue)
- [Node.js 24.19.0 (LTS)](https://nodejs.org/en/blog/release/v24.19.0) — Adds text imports, buffer reuse in `fs.readFile()` and new TCP keepalive options. (summary from the issue)
- [Shai-Hulud Is Back](https://research.jfrog.com/post/shai-hulud-is-back-august/) — JFrog's Shavit Satou on a credential-stealing worm spread through a fake `keyv` 6.0 to over 400 packages. (summary from the issue)
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — npm 12's default-off install scripts, which blunt this kind of worm. (summary from the issue)
- [vlt 1.0](https://www.vlt.io/blog/1-0) — Darcy Clarke's drop-in npm alternative reaches 1.0 with `vlt query` and hosted private registries. (summary from the issue)
- [The massive hole in the npm ecosystem](https://www.vlt.io/blog/the-massive-hole-in-the-npm-ecosystem) — Darcy's 2023 post on manifest confusion in npm. (summary from the issue)

### In brief

- [Express security releases: body-parser](https://expressjs.com/en/blog/2026-07-31-security-releases/) — Fixes for a denial-of-service bug in body-parser. (summary from the issue)
- [net.BlockList docs](https://nodejs.org/api/net.html#class-netblocklist) — The class for blocking IP addresses and ranges, gaining new methods. (summary from the issue)
- [Node PR #64974](https://github.com/nodejs/node/pull/64974) — The PR adding `net.BlockList` methods and speedups. (summary from the issue)
- [Web Worker API for Node (PR #64894)](https://github.com/nodejs/node/pull/64894) — A proposal and early implementation of the HTML spec's Web Worker API. (summary from the issue)
- [ZIP support in node:zlib (commit)](https://github.com/nodejs/node/commit/5ba72ae7bc42fb3f884c860e7a4f7800794984f8) — The commit adding ZIP archive support for a future release. (summary from the issue)
- [What's New in Mongoose 9.9](https://thecodebarbarian.com/mongoose-99-perf.html) — Valeri Karpov on major performance gains in the MongoDB ODM. (summary from the issue)
- [Debugging Stuck Node.js Processes](https://engineering.myhoai.com/posts/debugging-stuck-node-js-processes/) — Winona Schroeer-Smith's technique for finding event-loop blockers that never yield. (summary from the issue)

### Code and tools

- [anydoc](https://firecrawl.github.io/anydoc/) — Firecrawl's Rust library with Node and WASM bindings that converts 14 document formats to Markdown. (summary from the issue)
- [anydoc repo](https://github.com/firecrawl/anydoc) — Source for anydoc. (summary from the issue)
- [pdf-inspector](https://github.com/firecrawl/pdf-inspector) — A companion tool for PDF text extraction. (summary from the issue)
- [LiteParse](https://github.com/run-llama/liteparse#liteparse) — An alternative for OCR on scanned PDFs. (summary from the issue)
- [ioredis 6.0](https://github.com/redis/ioredis) — The first major in four years adds RESP3 and Redis 8.10 features. (summary from the issue)
- [RESP3 protocol spec](https://redis.io/docs/latest/develop/reference/protocol-spec/) — Redis's serialization protocol reference. (summary from the issue)
- [Redis 8.10 release notes](https://redis.io/docs/latest/operate/oss_and_stack/stack-with-enterprise/release-notes/redisce/redisos-8.10-release-notes/) — What's new in Redis 8.10. (summary from the issue)
- [MicroDiff 1.6](https://github.com/AsyncBanana/microdiff) — Fast object and array diffing, now with Temporal support. (summary from the issue)
- [Devalue 5.9](https://github.com/sveltejs/devalue) — Serialises cycles, repeated references, regexes, Maps, Sets and custom types. (summary from the issue)
- [Devalue playground](https://svelte.dev/playground/138d70def7a748ce9eda736ef1c71239) — Try devalue in the Svelte playground. (summary from the issue)
- [node-x11 3.8](https://sidorares.github.io/node-x11/) — A dependency-free X11 client with GLX/OpenGL support that can also run in the browser. (summary from the issue)
- [node-x11 playground](https://sidorares.github.io/node-x11/playground) — The browser playground. (summary from the issue)
- [pnpm 11.20](https://pnpm.io/blog/releases/11.20) — Mostly security hardening, plus an `npmjs:` prefix to pin dependencies to the public registry. (summary from the issue)
- [pnpm 12.0.0-rc.0](https://github.com/pnpm/pnpm/releases/tag/v12.0.0-rc.0) — The first pnpm 12 release candidate. (summary from the issue)
- [Hono 4.13.0 release](https://github.com/honojs/hono/releases/tag/v4.13.0) — Adds HTTP QUERY method support. (summary from the issue)
- [graphql-upload 18.0](https://github.com/jaydenseric/graphql-upload) — Middleware for GraphQL multipart requests. (summary from the issue)
- [cron-parser 5.7](https://github.com/harrisiirak/cron-parser) — Parse and manipulate cron expressions. (summary from the issue)

### Elsewhere in the ecosystem

- [Hashbang comments video](https://www.youtube.com/watch?v=o98XmRVjxWs) — Mat Marquis on the hashbang comments that are part of the JavaScript spec. (summary from the issue)
- [ECMAScript hashbang grammar](https://tc39.es/ecma262/multipage/ecmascript-language-lexical-grammar.html#sec-hashbang) — The spec section defining hashbang comments. (summary from the issue)
- [Flue 2.0](https://flueframework.com/blog/flue-2/) — Fred K. Schott's TypeScript agent framework reaches v2. (summary from the issue)
- [Deno v. Oracle trademark case filing](https://ttabvue.uspto.gov/ttabvue/v?pno=92086835&pty=CAN&eno=26) — Deno agreed to a fifth extension as discovery continues in the JavaScript trademark dispute. (summary from the issue)
- [SQLite reliability talk](https://www.youtube.com/watch?v=V_qzqY1bb7I) — Richard Hipp's 50-minute talk on the tools, practices and design choices behind SQLite's reliability. (summary from the issue)
- [State of CSS 2026 results](https://2026.stateofcss.com/en-US/) — Survey results are out. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 26.7 adds untested-file coverage, 24.19.0 LTS adds text imports and keepalive options. · area: runtime
- [keyv](https://github.com/jaredwray/keyv) — Key-value storage library abused via a fake 6.0 release. · area: databases-orms
- [pnpm](https://pnpm.io/) — Package manager; 11.20 adds an npmjs: prefix and 12.0 RC is out. · area: build-tooling
- [npm](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — Package manager whose v12 blocks install scripts by default. · area: build-tooling
- [vlt](https://www.vlt.io/blog/1-0) — npm alternative with CSS-like dependency queries; 1.0 released. · area: build-tooling
- [body-parser](https://expressjs.com/en/blog/2026-07-31-security-releases/) — Express body parser with a DoS fix. · area: web-frameworks
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 9.9 brings major performance gains. · area: databases-orms
- [anydoc](https://github.com/firecrawl/anydoc) — Converts 14 document formats to Markdown. · area: utilities
- [pdf-inspector](https://github.com/firecrawl/pdf-inspector) — PDF text extraction. · area: utilities
- [LiteParse](https://github.com/run-llama/liteparse) — PDF parser with OCR. · area: utilities
- [ioredis](https://github.com/redis/ioredis) — Redis client; 6.0 adds RESP3 and Redis 8.10 features. · area: databases-orms
- [microdiff](https://github.com/AsyncBanana/microdiff) — Object and array diffing; 1.6 adds Temporal support. · area: utilities
- [devalue](https://github.com/sveltejs/devalue) — Serialiser beyond JSON.stringify; 5.9 released. · area: utilities
- [x11](https://sidorares.github.io/node-x11/) — X Window System client for Node; 3.8 released. · area: frontend-ui
- [hono](https://github.com/honojs/hono) — Web-standards framework; 4.13 adds the QUERY method. · area: web-frameworks
- [graphql-upload](https://github.com/jaydenseric/graphql-upload) — GraphQL multipart upload middleware; 18.0 released. · area: web-frameworks
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron expression parser; 5.7 released. · area: utilities
- [Flue](https://flueframework.com/blog/flue-2/) — TypeScript agent framework; 2.0 released. · area: ai-llm

## Worth learning next

- Querying a dependency graph (vlt query, npm query) to audit what a worm could reach.
- RESP3 changes when moving to ioredis 6 or node-redis 6.

## Source

- Issue on the web: https://nodeweekly.com/issues/636
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd7d059acfb614)
