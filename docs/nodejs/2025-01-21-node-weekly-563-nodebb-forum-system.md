---
title: "Node Weekly #563: NodeBB, the Node.js powered forum system"
source: "Node Weekly"
date: 2025-01-21
topic: nodejs
tags: [node-weekly, nodebb, security-releases, supply-chain-security, nestjs, data-validation]
link: "https://nodeweekly.com/issues/563"
gmail_thread: "19489d7c6abe3945"
---

## Summary

NodeBB 4.0, a long-running Node forum platform, adds federation with other instances and the wider fediverse. The issue also flags security releases across all supported Node lines, NestJS 11 moving to Express 5, Vercel and Dependabot dropping old Node and npm versions, and typosquatting packages imitating Chalk and Chokidar. Tool news includes ArkType 2.0, react-nil 2.0, Electron 34 and file-type 20.

## Key takeaways

- Node shipped security releases for 23.x, 22.x, 20.x and 18.x on January 21, 2025; patch all lines you run.
- NestJS 11 switches its default HTTP adapter to Express 5; check the v10-to-v11 migration guide.
- Vercel deprecates Node 18 on August 1, 2025, and Dependabot no longer supports npm 6 (npm 9+ required).
- Socket found malicious packages typosquatting Chalk and Chokidar that carry a kill switch; double-check package names on install.
- Node's type stripping won't handle TypeScript enums; use `--experimental-transform-types`, tsx, or enum alternatives.
- ArkType 2.0 infers TypeScript types 1:1 from schemas and uses them as runtime validators.

## Links

### Featured

- [NodeBB v4.0.0 Released](https://community.nodebb.org/topic/18545/nodebb-v4.0.0-federate-good-times-come-on) — NodeBB 4 adds federation with other NodeBB instances and the fediverse (summary from the issue)
- [NodeBB GitHub repo](https://github.com/NodeBB/NodeBB) — Source for the GPL-licensed forum software (summary from the issue)
- [NodeBB officially joins the fediverse](https://wedistribute.org/2025/01/nodebb-officially-joins-fediverse/) — Coverage of how NodeBB's federation works (summary from the issue)
- [The January 21, 2025 Security Releases](https://nodejs.org/en/blog/vulnerability/january-2025-security-releases) — Node announces security fixes for the 23.x, 22.x, 20.x and 18.x lines (summary from the issue)

### In brief

- [NestJS 11.0 release](https://github.com/nestjs/nest/releases/tag/v11.0.0) — NestJS 11 is out and moves to Express v5 (summary from the issue)
- [NestJS migration guide](https://docs.nestjs.com/migration-guide) — Steps for upgrading from v10 to v11 (summary from the issue)
- [Vercel deprecates Node 18](https://vercel.com/changelog/node-js-18-is-being-deprecated) — Node 18 builds on Vercel are deprecated from August 1, 2025 (summary from the issue)
- [Dependabot drops npm v6](https://github.blog/changelog/2025-01-20-dependabot-will-no-longer-support-npm-v6/) — Dependabot now requires npm 9 or later (summary from the issue)

### Articles

- [TypeScript Enums: Use Cases and Alternatives](https://2ality.com/2025/01/typescript-enum-patterns.html) — Axel Rauschmayer looks at enums, which Node's type stripping won't support, and patterns to use instead (summary from the issue)
- [Node full TypeScript support docs](https://nodejs.org/api/typescript.html#full-typescript-support) — Node docs on `--experimental-transform-types` and using tsx for full TypeScript (summary from the issue)
- [Kill Switch Hidden in npm Packages Typosquatting Chalk and Chokidar](https://socket.dev/blog/kill-switch-hidden-in-npm-packages-typo-squatting-chalk-and-chokidar) — Socket details malicious lookalike packages of two popular libraries (summary from the issue)
- [Promise.race and Promise.all Are Not "Fair"](https://v5.chriskrycho.com/notes/javascript-promise-race-and-promise-all-are-not-fair/) — Chris Krycho shows these combinators favour earlier entries rather than being random (summary from the issue)
- [Fetch and HTTP/2 Support in Node, Bun and Deno](https://blog.disintegrator.dev/posts/http2-support-in-js-runtimes/) — Georges Haidar compares how each runtime's fetch handles HTTP/2 (summary from the issue)

### Code and tools

- [ArkType 2.0](https://arktype.io/docs/blog/2.0) — Schema validation library that mirrors TypeScript types at runtime (summary from the issue)
- [ArkType setup guide](https://arktype.io/docs/intro/setup) — Getting-started docs for ArkType (summary from the issue)
- [react-nil](https://github.com/pmndrs/react-nil) — A React "null renderer" for using hooks, Suspense and context in apps that render nothing, like Node services; 2.0 (summary from the issue)
- [Electron 34.0.0](https://www.electronjs.org/blog/electron-34-0) — Updates to Chromium 132 and Node 20.18.1 and can inspect the call stack of unresponsive renderers (summary from the issue)
- [file-type](https://github.com/sindresorhus/file-type) — Detects binary file formats from magic numbers; 20.0 adds formats and ZIP decompression (summary from the issue)
- [Happy DOM](https://github.com/capricorn86/happy-dom) — Headless browser implementation; 16.7 can simulate local servers serving files (summary from the issue)
- [Happy DOM virtual server docs](https://github.com/capricorn86/happy-dom/wiki/IVirtualServer) — Wiki page for the new virtual server feature (summary from the issue)
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node; 11.8 supports SQLite 3.48.0 (summary from the issue)
- [SQLite 3.48.0 release log](https://www.sqlite.org/releaselog/3_48_0.html) — Changes in the bundled SQLite version (summary from the issue)
- [Faker 9.4 release](https://github.com/faker-js/faker/releases/tag/v9.4.0) — Fake test data generator release (summary from the issue)
- [Ableton.js](https://github.com/leolabs/ableton-js) — Control the Ableton DAW from Node; 3.6 (summary from the issue)
- [Nightwatch.js](https://github.com/nightwatchjs/nightwatch) — End-to-end testing framework; 3.11 (summary from the issue)
- [pg-diff](https://michaelsogos.github.io/pg-diff/) — Compares PostgreSQL schemas and data; 3.0 (summary from the issue)
- [qs](https://github.com/ljharb/qs) — Query string parser and stringifier; 6.14 (summary from the issue)
- [YouTube.js](https://github.com/LuanRT/YouTube.js) — Client for YouTube's private API; 13.0 (summary from the issue)
- [Commander.js 13.1 release](https://github.com/tj/commander.js/releases/tag/v13.1.0) — CLI framework release (summary from the issue)

### Elsewhere in JavaScript

- [Learn Yjs](https://learn.yjs.dev/) — In-progress tutorials for building realtime collaborative apps with the Yjs CRDT (summary from the issue)
- [Bun v1.1.44](https://bun.sh/blog/bun-v1.1.44) — Bun adds on-demand frontend bundling to `Bun.serve()` (summary from the issue)
- [Introduction to WebAssembly](https://hemath.dev/blog/webassembly/introduction-to-webassembly/) — An accessible intro to WebAssembly basics (summary from the issue)
- [Astro's 2024 year in review](https://astro.build/blog/year-in-review-2024/) — The Astro framework recaps its year (summary from the issue)
- [Google begins requiring JavaScript for Google Search](https://techcrunch.com/2025/01/17/google-begins-requiring-javascript-for-google-search/) — TechCrunch on Google search now needing JavaScript enabled (summary from the issue)

## Packages and tools

- [NodeBB](https://github.com/NodeBB/NodeBB) — Node forum software; 4.0 adds fediverse federation. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; January 2025 security releases for 18-23. · area: runtime
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework; 11.0 moves to Express 5. · area: web-frameworks
- [chalk](https://www.npmjs.com/package/chalk) — Terminal styling library imitated by typosquats. · area: cli-terminal
- [chokidar](https://www.npmjs.com/package/chokidar) — File watcher imitated by typosquats. · area: utilities
- [tsx](https://www.npmjs.com/package/tsx) — Runs TypeScript in Node with full transform support. · area: build-tooling
- [arktype](https://www.npmjs.com/package/arktype) — TypeScript-mirroring runtime validation; 2.0. · area: data-validation
- [react-nil](https://github.com/pmndrs/react-nil) — React renderer that renders nothing, for non-UI apps; 2.0. · area: utilities
- [Electron](https://www.electronjs.org/) — Desktop app framework; 34.0 with Chromium 132 and Node 20.18.1. · area: frontend-ui
- [file-type](https://github.com/sindresorhus/file-type) — File type detection by magic numbers; 20.0. · area: utilities
- [happy-dom](https://github.com/capricorn86/happy-dom) — Headless browser for tests; 16.7 adds a virtual server. · area: testing
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Synchronous SQLite bindings; 11.8. · area: databases-orms
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data generator; 9.4. · area: testing
- [ableton-js](https://github.com/leolabs/ableton-js) — Control Ableton Live from Node; 3.6. · area: utilities
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — E2E testing framework; 3.11. · area: testing
- [pg-diff](https://michaelsogos.github.io/pg-diff/) — PostgreSQL schema and data diff tool; 3.0. · area: databases-orms
- [qs](https://github.com/ljharb/qs) — Query string parsing; 6.14. · area: http-networking
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — YouTube private API client; 13.0. · area: utilities
- [commander](https://github.com/tj/commander.js) — CLI framework; 13.1. · area: cli-terminal
- [yjs](https://github.com/yjs/yjs) — CRDT library for collaborative apps. · area: utilities
- [Bun](https://bun.sh/) — Runtime; 1.1.44 adds frontend bundling in Bun.serve. · area: runtime
- [Astro](https://astro.build/) — Web framework that published a 2024 review. · area: frontend-ui

## Worth learning next

- Supply-chain defences: lockfile review, install-script policies and tools like Socket for catching typosquats.
- Plan the NestJS 11 / Express 5 upgrade path for existing services.
- HTTP/2 behaviour of fetch in Node versus undici's own agent options.

## Source

- Issue on the web: https://nodeweekly.com/issues/563
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19489d7c6abe3945)
