---
title: "Node Weekly #530: Node.js 22 has entered the building"
source: "Node Weekly"
date: 2024-04-30
topic: nodejs
tags: [node-weekly, nodejs-releases, node-22, es-modules, typescript, v8]
link: "https://nodeweekly.com/issues/530"
gmail_thread: "18f2f39cefef5256"
---

## Summary

Node.js 22.0 is out as the new Current release, due to become active LTS in October and supported until about 2027. It enables V8's Maglev compiler by default, moves to V8 12.4, adds `node --run`, a stable `--watch`, a default WebSocket client and `require(esm)`. The issue also covers TypeScript 5.5 beta, Ryan Dahl on why JSR is not just another package manager, native `.env` loading, and a batch of tool releases including Pino 9.0 and ws 8.17.

## Key takeaways

- Node 22 is Current now, becomes active LTS in October 2024 and should be maintained into roughly 2027.
- V8's Maglev compiler is on by default, which helps shorter-lived programs like CLIs.
- V8 12.4 brings iterator helpers, new Set methods and `Array.fromAsync`.
- `node --run <script>` runs package.json scripts directly, `node --watch` is stable, and the built-in WebSocket client is enabled by default.
- `require(esm)` support starts native CJS/ESM interop in Node 22.
- Node has loaded `.env` files natively since 20.6.0, so dotenv is optional for simple cases.
- TypeScript 5.5 beta adds inferred type predicates and lets ESM users import named exports from the `typescript` package.

## Links

- [Node.js 22.0 (Current) Released](https://nodejs.org/en/blog/announcements/v22-release-announce) — The Node 22 announcement with its release schedule and new features. (summary from the issue)
- [Previous releases](https://nodejs.org/en/about/previous-releases) — Node's release schedule and support timelines. (summary from the issue)

### What's new in Node 22

- [Maglev: V8's fastest optimizing JIT](https://v8.dev/blog/maglev) — The V8 compiler now enabled by default in Node 22. (summary from the issue)
- [Iterator helpers proposal](https://github.com/tc39/proposal-iterator-helpers) — The TC39 proposal for map, filter and friends on iterators, now in V8 12.4. (summary from the issue)
- [Set methods proposal](https://github.com/tc39/proposal-set-methods) — Union, intersection and other Set methods. (summary from the issue)
- [Array.fromAsync proposal](https://github.com/tc39/proposal-array-from-async/blob/main/README.md) — Builds arrays from async iterables. (summary from the issue)
- [Using node --watch instead of nodemon](https://www.jamesqquick.com/blog/using-node-watch-instead-of-nodemon/) — Watch mode, now stable, as a nodemon replacement. (summary from the issue)
- [Bringing require(esm) to Node](https://joyeecheung.github.io/blog/2024/03/18/require-esm-in-node-js/) — Background on requiring ES modules from CommonJS. (summary from the issue)

### Articles

- [Native Support for CJS/ESM Interoperability Begins in Node 22](https://zacharylee.substack.com/p/native-support-for-cjsesm-interoperability) — Overview of how Node 22 handles mixing CommonJS and ES modules. (summary from the issue)
- [Announcing TypeScript 5.5 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-5-5-beta/) — Beta with inferred type predicates and ESM named exports from the npm package. (summary from the issue)
- [Inferred type predicates](https://devblogs.microsoft.com/typescript/announcing-typescript-5-5-beta/#inferred-type-predicates) — The section on TypeScript inferring type guards. (summary from the issue)
- [JavaScript Weekly](https://javascriptweekly.com/) — Sister newsletter pointed to for more TypeScript coverage. (summary from the issue)
- [JSR is Not 'Another Package Manager'](https://deno.com/blog/jsr-is-not-another-package-manager) — Ryan Dahl argues JSR rethinks package distribution for the ESM era. (summary from the issue)
- [You might not need dotenv](https://javascript.plainenglish.io/ditch-dotenv-node-js-now-natively-supports-env-file-loading-8b9b2d49b2d2) — Node's native `.env` loading since 20.6.0. (summary from the issue)
- [Web Scraping Like a Pro: Unlocking the Power of Impersonation](https://lev.engineer/blog/web-scraping-like-a-pro-unlocking-the-power-of-impersonation) — Scraping techniques alongside the ethics involved. (summary from the issue)

### Code and tools

- [YouTube.js](https://github.com/LuanRT/YouTube.js) — Unofficial YouTube client using the InnerTube API for Node, Deno and browsers. (summary from the issue)
- [get-windows](https://github.com/sindresorhus/get-windows) — Gets titles, IDs and bounds of open windows on macOS, Linux (X11) and Windows. (summary from the issue)
- [browser-or-node 3.0](https://www.npmjs.com/package/browser-or-node) — Detects whether code runs in a browser, Node, a Web Worker or Deno. (summary from the issue)
- [cron-schedule 5.0](https://github.com/P4sca1/cron-schedule) — Parses and schedules cron expressions in browsers, Node or Deno. (summary from the issue)
- [Odiff](https://github.com/dmtrKovalenko/odiff) — Fast pixel-by-pixel image diffing CLI and library, written mostly in OCaml. (summary from the issue)
- [Introducing rcompat](https://primatejs.com/blog/introducing-rcompat) — Runtime compatibility layer for server-side JavaScript. (summary from the issue)
- [TsumiLink](https://github.com/Fyphen1223/TsumiLink) — Client compatible with Lavalink and NodeLink audio servers. (summary from the issue)
- [x-crawl](https://github.com/coder-hxl/x-crawl) — AI-assisted web crawler library. (summary from the issue)

### Releases

- [Knip 5.11.0](https://github.com/webpro/knip) — Finds unused files, dependencies and exports, now with caching and watch mode. (summary from the issue)
- [Knip caching announcement](https://twitter.com/webprolific/status/1782695065380684124) — Author's post on the new caching and watch support. (summary from the issue)
- [better-sqlite3 9.6](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node, now SQLite 3.45.3. (summary from the issue)
- [SQLite 3.45.3 release log](https://sqlite.org/releaselog/3_45_3.html) — Changes in the bundled SQLite. (summary from the issue)
- [TestCafe 3.6](https://github.com/DevExpress/testcafe/releases/tag/v3.6.0) — End-to-end web testing framework release. (summary from the issue)
- [exiftool-vendored 26.0](https://github.com/photostructure/exiftool-vendored.js) — Cross-platform ExifTool access for media metadata. (summary from the issue)
- [JSPyBridge 1.2](https://github.com/extremeheat/JSPyBridge) — Call Python from Node and Node from Python. (summary from the issue)
- [Slonik 41.1](https://github.com/gajus/slonik) — Type-safe Postgres client. (summary from the issue)
- [ws 8.17](https://github.com/websockets/ws/releases/tag/8.17.0) — Fast WebSocket library release. (summary from the issue)
- [Pino 9.0](https://getpino.io/) — Fast JSON logger, new major version. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/announcements/v22-release-announce) — Runtime; 22.0 adds Maglev by default, V8 12.4, node --run, stable --watch, WebSocket client and require(esm). · area: runtime
- [V8](https://v8.dev/blog/maglev) — JavaScript engine; 12.4 with Maglev, iterator helpers and Set methods. · area: runtime
- [nodemon](https://www.npmjs.com/package/nodemon) — File watcher that node --watch can replace. · area: cli-terminal
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-5-beta/) — Typed JavaScript; 5.5 beta with inferred type predicates. · area: build-tooling
- [JSR](https://deno.com/blog/jsr-is-not-another-package-manager) — ESM-era package registry. · area: build-tooling
- [dotenv](https://www.npmjs.com/package/dotenv) — .env loader that Node's native support can replace. · area: utilities
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — Unofficial YouTube InnerTube client. · area: http-networking
- [get-windows](https://github.com/sindresorhus/get-windows) — Metadata about open windows. · area: utilities
- [browser-or-node](https://www.npmjs.com/package/browser-or-node) — Runtime environment detection; 3.0 released. · area: utilities
- [cron-schedule](https://github.com/P4sca1/cron-schedule) — Cron parser and scheduler; 5.0 released. · area: utilities
- [odiff](https://github.com/dmtrKovalenko/odiff) — Pixel-by-pixel image diffing. · area: testing
- [rcompat](https://primatejs.com/blog/introducing-rcompat) — Server runtime compatibility layer. · area: runtime
- [TsumiLink](https://github.com/Fyphen1223/TsumiLink) — Lavalink and NodeLink client. · area: utilities
- [x-crawl](https://github.com/coder-hxl/x-crawl) — AI-assisted crawler. · area: ai-llm
- [knip](https://github.com/webpro/knip) — Unused code finder; 5.11 adds caching and watch. · area: build-tooling
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 9.6 bundles SQLite 3.45.3. · area: databases-orms
- [TestCafe](https://github.com/DevExpress/testcafe/releases/tag/v3.6.0) — End-to-end testing; 3.6 released. · area: testing
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool wrapper; 26.0 released. · area: utilities
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Node and Python interop; 1.2 released. · area: utilities
- [slonik](https://github.com/gajus/slonik) — Postgres client; 41.1 released. · area: databases-orms
- [ws](https://github.com/websockets/ws/releases/tag/8.17.0) — WebSocket library; 8.17 released. · area: http-networking
- [pino](https://getpino.io/) — JSON logger; 9.0 released. · area: observability

## Worth learning next

- Planning an upgrade to Node 22 LTS: Maglev, require(esm) and removed flags.
- Iterator helpers and new Set methods for cleaner data processing code.
- Replacing nodemon and dotenv with `--watch` and `--env-file`.

## Source

- Issue on the web: https://nodeweekly.com/issues/530
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18f2f39cefef5256)
