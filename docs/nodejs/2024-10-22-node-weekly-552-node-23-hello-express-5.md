---
title: "Node Weekly #552: Node v23, and a proper hello to Express v5"
source: "Node Weekly"
date: 2024-10-22
topic: nodejs
tags: [node-weekly, nodejs-releases, express, es-modules, hono, testing]
link: "https://nodeweekly.com/issues/552"
gmail_thread: "192b4ed2209a575e"
---

## Summary

Node v23.0.0 starts a new Current line: `require()` of ES modules is on by default, 32-bit Windows support is dropped, and `node --run` is stable, while Node 22.10.0 also gets a stable `node --run`. Express v5 finally has its official release post, Evert Pot warns that top-level `await` blocks `require(esm)`, and Hono's creator tells the framework's story. Other pieces question rewriting JS tools in faster languages and list Node testing practices; tools include Javet 4 for embedding Node in the JVM, route-list, Electron 33 and the MongoDB driver 6.10.

## Key takeaways

- Node 23 enables loading ESM through `require()` by default, drops 32-bit Windows builds and makes `node --run` stable.
- `require(esm)` only works if the module graph has no top-level `await`, so adding TLA to a library can be a breaking change.
- Express v5 is officially released but still described as "bleeding edge," with security and process work remaining.
- Hono runs the same Express-like app code on Cloudflare Workers, Deno, Bun and Node.
- Nolan Lawson questions whether rewriting JS tooling in Rust, Zig or Go is always worth losing JS contributors and hackability.
- Electron 33 moves to Chromium 130, V8 13.0 and Node 20.18.0.

## Links

- [Node v23.0.0 (Current) Released](https://nodejs.org/en/blog/release/v23.0.0) — New release line with `require()` of ESM on by default, no 32-bit Windows, and stable `node --run`. (summary from the issue)
- [`node --run` docs](https://nodejs.org/api/cli.html#--run) — CLI docs for running package.json scripts with `node --run`. (summary from the issue)
- [Node.js v22.10.0 (Current)](https://nodejs.org/en/blog/release/v22.10.0) — A release with an enhancement for ESM package authors and a stable `node --run`. (summary from the issue)
- [Introducing Express v5: The Official Express v5 Release Post](https://expressjs.com/2024/10/15/v5-release.html) — Wes Todd's official post tying up loose ends and setting out the plan; v5 is still bleeding edge. (summary from the issue)
- [How Top-Level `await` Could Break Compatibility](https://evertpot.com/using-top-level-await-is-bc-break/) — Evert Pot explains that `require()` of ESM fails if the module uses top-level `await`. (summary from the issue)
- [The Story of the Hono Web Framework](https://blog.cloudflare.com/the-story-of-web-framework-hono-from-the-creator-of-hono/) — Yusuke Wada on creating Hono, a light framework for any JavaScript runtime. (summary from the issue)
- [Hono](https://hono.dev/) — The framework's homepage. (summary from the issue)
- [Why I'm Skeptical of Rewriting JavaScript Tools in 'Faster' Languages](https://nolanlawson.com/2024/10/20/why-im-skeptical-of-rewriting-javascript-tools-in-faster-languages/) — Nolan Lawson questions moving JS build tools to Rust, Zig or Go. (summary from the issue)
- [Best Testing Practices in Node.js](https://blog.appsignal.com/2024/10/16/best-testing-practices-in-nodejs.html) — Fifteen practices for efficient, maintainable Node tests. (summary from the issue)
- [How Node.js Can Now Run TypeScript](https://samthor.au/2024/node-run-typescript/) — Sam Thorogood on Node's built-in TypeScript support. (summary from the issue)
- [How to Convert CommonJS to ESM](https://deno.com/blog/convert-cjs-to-esm) — Deno's guide to migrating CommonJS code to ES modules. (summary from the issue)

### Code and tools

- [Javet 4.0](https://www.caoccao.com/Javet/) — Embed Node and V8 directly in Java apps, with mixed platform support. (summary from the issue)
- [Javet major features](https://www.caoccao.com/Javet/#major-features) — Javet's feature and platform support list. (summary from the issue)
- [Javet GitHub repo](https://github.com/caoccao/Javet) — Source for Javet. (summary from the issue)
- [Ultimate ExpressJS Starter](https://github.com/ghostlexly/ultimate-expressjs-starter-kit) — A batteries-included TypeScript Express boilerplate, strong on file uploads. (summary from the issue)
- [route-list](https://github.com/VladimirMikulic/route-list) — CLI that lists all routes of an Express, Koa, Hapi or Fastify app. (summary from the issue)
- [Electron 33.0](https://www.electronjs.org/blog/electron-33-0) — Upgrades to Chromium 130, V8 13.0 and Node 20.18.0 without major new features. (summary from the issue)
- [MongoDB Node.js Driver 6.10](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.10.0) — Adds the bulk write API for MongoDB 8.0+. (summary from the issue)
- [better-sqlite3 11.5](https://github.com/WiseLibs/better-sqlite3) — Now supports SQLite 3.47.0 and Node 23. (summary from the issue)
- [SQLite 3.47.0 release log](https://sqlite.org/releaselog/3_47_0.html) — Changes in the bundled SQLite version. (summary from the issue)
- [cookie 1.0](https://www.npmjs.com/package/cookie) — HTTP cookie parser and serializer reaches 1.0. (summary from the issue)
- [js-bson 6.9](https://github.com/mongodb/js-bson/releases/tag/v6.9.0) — MongoDB's BSON parser. (summary from the issue)
- [Fedify 1.1](https://github.com/dahlia/fedify) — TypeScript framework for ActivityPub servers. (summary from the issue)
- [Strapi 5.1](https://github.com/strapi/strapi/releases/tag/v5.1.0) — Node headless CMS release. (summary from the issue)
- [Pino 9.5](https://github.com/pinojs/pino) — Fast JSON logger. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v23.0.0) — Runtime; v23 enables require(esm) by default and stabilizes node --run. · area: runtime
- [express](https://expressjs.com/2024/10/15/v5-release.html) — Web framework; official v5 release post. · area: web-frameworks
- [hono](https://hono.dev/) — Multi-runtime web framework. · area: web-frameworks
- [Javet](https://github.com/caoccao/Javet) — Node and V8 in the JVM; 4.0 released. · area: runtime
- [route-list](https://github.com/VladimirMikulic/route-list) — Lists routes of Node web apps. · area: cli-terminal
- [electron](https://www.electronjs.org/blog/electron-33-0) — Desktop framework; 33.0 released. · area: frontend-ui
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.10.0) — MongoDB driver; 6.10 adds bulk write API. · area: databases-orms
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 11.5 supports Node 23. · area: databases-orms
- [cookie](https://www.npmjs.com/package/cookie) — Cookie parser; 1.0 released. · area: http-networking
- [bson](https://github.com/mongodb/js-bson/releases/tag/v6.9.0) — BSON parser; 6.9 released. · area: databases-orms
- [@fedify/fedify](https://github.com/dahlia/fedify) — ActivityPub server framework; 1.1 released. · area: web-frameworks
- [@strapi/strapi](https://github.com/strapi/strapi/releases/tag/v5.1.0) — Headless CMS; 5.1 released. · area: web-frameworks
- [pino](https://github.com/pinojs/pino) — JSON logger; 9.5 released. · area: observability

## Worth learning next

- Publishing libraries that work with `require(esm)`: avoid top-level await and check `exports` conditions.
- Replacing npm scripts runner calls with `node --run` in CI.
- Evaluating Hono for services that may run on both Node and edge runtimes.

## Source

- Issue on the web: https://nodeweekly.com/issues/552
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/192b4ed2209a575e)
