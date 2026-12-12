---
title: "Node Weekly #621: Playwright's exciting new page.screencast API"
source: "Node Weekly"
date: 2026-04-23
topic: nodejs
tags: [node-weekly, playwright, package-managers, typescript, native-addons, databases]
link: "https://nodeweekly.com/issues/621"
gmail_thread: "19dbaffea7327943"
---

## Summary

This issue introduces aube, a new performance-focused package manager from the author of mise, and shows how .NET Native AOT can compile C# into native Node addons. TypeScript 7.0 beta (the Go-based compiler, about 10x faster) arrives, a Node feature for package maps is in progress, and NodeConf EU returns to Bologna. It closes with Playwright 1.59's `page.screencast` API for scripted, annotated video recording, plus releases like Optique 1.0, rocksdb-js and Bun 1.3.13.

## Key takeaways

- aube is a new Node package manager aimed at raw speed and drop-in compatibility, with security-focused defaults.
- C# and other .NET languages can now build Node addons by compiling with Native AOT into shared libraries that expose N-API entry points.
- TypeScript 7.0 beta is the Go-native compiler at roughly 10x the speed; 6.0's deprecations become hard errors in 7.0, so fix them first.
- A proposed Node "package maps" feature would resolve packages from a static JSON file instead of walking `node_modules`.
- Playwright 1.59 adds `page.screencast` for finer video recording with annotations and HTML overlays, and a `playwright-cli show` dashboard.
- Bun 1.3.13 adds test isolation, parallel runs and changed-only test selection, and uses about 5% less memory.
- NodeConf EU runs September 29-30 in Bologna.

## Links

### Featured

- [aube: A New Node.js Package Manager](https://aube.en.dev/) — Jeff Dickey's new package manager focused on performance, drop-in compatibility and secure defaults. (summary from the issue)
- [Writing Node.js Addons with .NET Native AOT](https://devblogs.microsoft.com/dotnet/writing-nodejs-addons-with-dotnet-native-aot/) — Microsoft shows how to compile C# with Native AOT into shared libraries that expose N-API entry points, making them loadable Node addons. (summary from the issue)

### In brief

- [NodeConf EU](https://www.nodeconf.eu/) — The conference returns September 29-30 in Bologna, with tickets on sale and a call for speakers open. (summary from the issue)
- [PR: package maps for Node](https://github.com/nodejs/node/pull/62239) — Maël Nison's work on resolving packages from a static JSON map rather than searching `node_modules`. (summary from the issue)
- [TypeScript 7.0 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-beta/) — First beta of the native Go port, about ten times faster, where 6.0 deprecations become errors. (summary from the issue)
- [TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — The transitional release whose deprecations prepare code for 7.0. (summary from the issue)
- [TypeScript 7.0 JavaScript differences](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-beta/#javascript-differences) — Section of the beta post listing how JavaScript checking differs in 7.0. (summary from the issue)
- [Delivering a Dynamic Hexagonal World Map in 10KB](https://calibreapp.com/blog/building-our-beloved-hex-map) — Ben Schwarz builds a hexagon SVG world map with a Node pipeline that uses Turf.js to simplify GeoJSON. (summary from the issue)
- [Features Everyone Should Steal From npmx](https://nesbitt.io/2026/04/16/features-everyone-should-steal-from-npmx.html) — Andrew Nesbitt lists features of the npmx registry browser that other package tools should copy. (summary from the issue)

### Code and tools

- [Optique 1.0](https://optique.dev/) — First stable release of a type-safe, composable CLI parser with shell completion, config file support and man page generation. (summary from the issue)
- [Optique 1.0 vs Commander.js](https://hackers.pub/@hongminhee/2026/optique-10-discriminated-unions-for-cli) — Hong Minhee's post comparing Optique's discriminated-union approach with Commander.js. (summary from the issue)
- [Optique 1.0 changelog](https://github.com/dahlia/optique/blob/main/CHANGES.md#version-100) — The list of changes in 1.0. (summary from the issue)
- [DocMD](https://docmd.io/) — Zero-config Markdown documentation site generator with i18n and versioning. (summary from the issue)
- [DocMD 0.7.2](https://github.com/docmd-io/docmd/releases/tag/0.7.2) — Release adding a `deploy` command that outputs files for Docker, Nginx and Caddy. (summary from the issue)
- [rocksdb-js: New RocksDB Bindings for Node](https://www.harper.fast/resources/new-rocksdb-binding-for-node-js) — Harper introduces a modern native addon for the RocksDB key-value store. (summary from the issue)
- [rocksdb-js repo](https://github.com/HarperFast/rocksdb-js) — Source for the bindings. (summary from the issue)
- [Bun v1.3.13](https://bun.com/blog/bun-v1.3.13) — Adds `bun test` isolation, parallelism and affected-only runs, cuts memory by 5% and speeds up `bun install`. (summary from the issue)
- [pnpm/action-setup](https://github.com/pnpm/action-setup) — GitHub Action for installing pnpm, now supporting pnpm 11. (summary from the issue)
- [pnpm v11.0.0-rc.0](https://github.com/pnpm/pnpm/releases/tag/v11.0.0-rc.0) — The pnpm 11 release candidate the action supports. (summary from the issue)
- [node-mssql 12.5](https://github.com/tediousjs/node-mssql) — SQL Server client that now supports per-request timeouts. (summary from the issue)
- [type-flag 4.2](https://github.com/privatenumber/type-flag) — Strongly typed command-line argument parser. (summary from the issue)
- [MongoDB Node.js Driver v7.2.0](https://github.com/mongodb/node-mongodb-native/releases/tag/v7.2.0) — Release of the official MongoDB driver. (summary from the issue)
- [Mongoose 9.5](https://github.com/Automattic/mongoose/releases/tag/9.5.0) — Release of the MongoDB object modelling library. (summary from the issue)
- [pg-boss 12.16](https://timgit.github.io/pg-boss/) — Postgres-backed job queue for Node. (summary from the issue)
- [xero-node 15.0](https://github.com/XeroAPI/xero-node) — Node SDK for the Xero accounting API. (summary from the issue)
- [np 11.2](https://github.com/sindresorhus/np) — A friendlier, feature-rich replacement for `npm publish`. (summary from the issue)

### Playwright's page.screencast API

- [Playwright v1.59.0](https://github.com/microsoft/playwright/releases/tag/v1.59.0) — Adds `page.screencast` for granular video recording with annotations and custom HTML overlays, useful for documentation videos, plus a `playwright-cli show` dashboard for inspecting browsers. (summary from the issue)

## Packages and tools

- [aube](https://aube.en.dev/) — New fast, compatible Node package manager from the mise author. · area: build-tooling
- [.NET Native AOT](https://devblogs.microsoft.com/dotnet/writing-nodejs-addons-with-dotnet-native-aot/) — Compiles C# into native shared libraries usable as N-API Node addons. · area: runtime
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-beta/) — 7.0 beta is the Go-native compiler, about 10x faster. · area: build-tooling
- [Turf.js](https://www.npmjs.com/package/@turf/turf) — Geospatial analysis library used to simplify GeoJSON in the map pipeline. · area: utilities
- [Optique](https://optique.dev/) — Type-safe combinatorial CLI parser; 1.0 is the first stable release. · area: cli-terminal
- [Commander.js](https://www.npmjs.com/package/commander) — Established CLI parser Optique is compared with. · area: cli-terminal
- [docmd](https://github.com/docmd-io/docmd/releases/tag/0.7.2) — Markdown docs site generator; 0.7.2 adds a `deploy` command. · area: build-tooling
- [rocksdb-js](https://github.com/HarperFast/rocksdb-js) — New native RocksDB bindings for Node. · area: databases-orms
- [Bun](https://bun.com/blog/bun-v1.3.13) — Runtime; 1.3.13 improves `bun test` and memory use. · area: runtime
- [pnpm/action-setup](https://github.com/pnpm/action-setup) — GitHub Action to install pnpm; v6 supports pnpm 11. · area: devops-infra
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 12.5 adds per-request timeouts. · area: databases-orms
- [type-flag](https://github.com/privatenumber/type-flag) — Typed CLI argument parser; 4.2 released. · area: cli-terminal
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v7.2.0) — Official MongoDB driver; 7.2.0 released. · area: databases-orms
- [mongoose](https://github.com/Automattic/mongoose/releases/tag/9.5.0) — MongoDB ODM; 9.5 released. · area: databases-orms
- [pg-boss](https://timgit.github.io/pg-boss/) — Postgres-backed job queue; 12.16 released. · area: messaging-queues
- [xero-node](https://github.com/XeroAPI/xero-node) — Xero accounting SDK; 15.0 released. · area: utilities
- [np](https://github.com/sindresorhus/np) — Better `npm publish`; 11.2 released. · area: build-tooling
- [Playwright](https://github.com/microsoft/playwright/releases/tag/v1.59.0) — Browser automation and testing; 1.59 adds `page.screencast` and `playwright-cli show`. · area: testing

## Worth learning next

- TypeScript 7 migration: clear 6.0 deprecation errors in backend repos before the native compiler lands.
- pg-boss as a Postgres-only alternative to Redis-backed job queues for Node services.
- How N-API addons work, whether written in C++, Rust or C#.

## Source

- Issue on the web: https://nodeweekly.com/issues/621
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dbaffea7327943)
