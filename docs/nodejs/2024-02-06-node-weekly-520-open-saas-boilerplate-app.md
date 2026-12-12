---
title: "Node Weekly #520: An open SaaS boilerplate app"
source: "Node Weekly"
date: 2024-02-06
topic: nodejs
tags: [node-weekly, web-frameworks, cli-tools, supply-chain-security, vector-search, security-releases]
link: "https://nodeweekly.com/issues/520"
gmail_thread: "18d7fb1e917af617"
---

## Summary

Wasp, a Rails-like framework for React, Node and Prisma, leads alongside its free Open SaaS starter app. The issue also covers a malicious npm package impersonating a Roblox API library, a delay to February's Node security releases, Deno 1.40, the Command Line Interface Guidelines and Commander.js 12, and tools such as Marked 12, Neutralinojs 5 and pkg-tools.

## Key takeaways

- Wasp plus the Open SaaS starter can scaffold much of a full-stack React and Node app quickly.
- A malicious npm package masqueraded as noblox.js to steal data from Roblox users; the real package is `noblox.js`.
- February 2024 Node security releases slipped from the 6th to Thursday 8 February.
- Deno 1.40 adds the Temporal API and the latest decorators proposal.
- clig.dev is an open guide to building good UNIX-style command-line programs, and Commander.js 12.0 was released the same week.
- Neutralinojs 5.0 builds desktop apps with the system's browser engine instead of bundling Chromium like Electron.
- better-sqlite3 9.4 ships SQLite 3.45.1.

## Links

- [Wasp](https://wasp-lang.dev/) — Rails-like full-stack framework for React, Node and Prisma. (summary from the issue)
- [Sails](https://sailsjs.com/) — Another Rails-style Node framework the issue compares Wasp with. (summary from the issue)
- [AdonisJS](https://adonisjs.com/) — TypeScript-first Node framework mentioned in the same comparison. (summary from the issue)
- [Open SaaS: free open source starter for React and Node.js](https://wasp-lang.dev/blog/2024/01/30/open-saas-free-open-source-starter-react-nodejs) — Wasp's announcement of an open-source SaaS boilerplate app. (summary from the issue)
- [Malicious npm Package Targeting Roblox Users for Data Theft](https://socket.dev/blog/malicious-npm-package-masquerades-as-noblox-js) — Socket breaks down a malicious package posing as a Roblox API library. (summary from the issue)
- [noblox.js](https://www.npmjs.com/package/noblox.js) — The legitimate package for working with Roblox from Node. (summary from the issue)

### In brief

- [February 2024 Node.js security releases](https://nodejs.org/en/blog/vulnerability/february-2024-security-releases) — Notice that the planned security releases moved to 8 February. (summary from the issue)
- [Deno v1.40](https://deno.com/blog/v1.40) — Deno release adding the Temporal API and the latest decorator syntax. (summary from the issue)
- [Temporal API docs](https://tc39.es/proposal-temporal/docs/) — Documentation for the TC39 Temporal date and time proposal. (summary from the issue)
- [Decorators proposal](https://github.com/tc39/proposal-decorators) — The TC39 decorators proposal that Deno now supports. (summary from the issue)

### Articles

- [Command Line Interface Guidelines](https://clig.dev/) — Open-source guide to writing better command-line programs, with some Node-specific advice. (summary from the issue)
- [Commander.js 12.0 release](https://github.com/tj/commander.js/releases/tag/v12.0.0) — New major version of the full-featured CLI framework. (summary from the issue)
- [Commander.js](https://github.com/tj/commander.js) — Repository for Commander.js. (summary from the issue)
- [How to Stream Files from Next.js Route Handlers](https://www.ericburel.tech/blog/nextjs-stream-files) — Eric Burel explains Node-specific API routes versus runtime-agnostic route handlers when streaming files in Next.js. (summary from the issue)
- [Topic Classification from Node with Astra Vector Search](https://thecodebarbarian.com/topic-classifiers-in-nodejs-using-astra-vector-search.html) — Valeri Karpov processes data in Node and stores it in a vector database for querying, using Mongoose and a JSON API driver. (summary from the issue)
- [DataStax Astra](https://www.datastax.com/products/datastax-astra) — The vector database used in that post. (summary from the issue)

### Code and tools

- [Marked.js 12.0](https://marked.js.org/) — Fast Markdown compiler updated for recent CommonMark spec changes. (summary from the issue)
- [CommonMark 0.31.2 changes](https://spec.commonmark.org/0.31.2/changes.html) — The CommonMark spec changes Marked now follows. (summary from the issue)
- [Meow 13.2](https://github.com/sindresorhus/meow) — Dependency-free CLI helper that handles flags and help text from one object. (summary from the issue)
- [merge-streams](https://github.com/sindresorhus/merge-streams) — Merges several streams into one. (summary from the issue)
- [Neutralinojs 5.0 release notes](https://neutralino.js.org/docs/release-notes/framework/#v500) — Lightweight Electron alternative that uses the installed browser engine. (summary from the issue)
- [Neutralinojs](https://neutralino.js.org/) — Project homepage. (summary from the issue)
- [pkg-tools 1.0](https://github.com/pkg-tools/pkg-tools) — Opinionated build toolchain over unbuild with typed config, producing CJS and ESM packages. (summary from the issue)
- [unbuild](https://github.com/unjs/unbuild) — The unjs build tool pkg-tools sits on. (summary from the issue)

### Releases

- [MikroORM 6.1](https://github.com/mikro-orm/mikro-orm/releases/tag/v6.1.0) — TypeScript ORM release. (summary from the issue)
- [query-string 8.2](https://github.com/sindresorhus/query-string) — Parse and stringify URL query strings. (summary from the issue)
- [better-sqlite3 9.4](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node, now with SQLite 3.45.1. (summary from the issue)
- [nvm-desktop 3.0](https://github.com/1111mp/nvm-desktop) — Electron app for managing Node versions. (summary from the issue)
- [xero-node 5.0](https://github.com/XeroAPI/xero-node) — Node SDK for the Xero accounting API. (summary from the issue)
- [gaxios 6.2](https://github.com/googleapis/gaxios) — Axios-like HTTP client built on node-fetch. (summary from the issue)
- [js-bson 6.3](https://github.com/mongodb/js-bson/releases/tag/v6.3.0) — MongoDB BSON parser for Node and browsers. (summary from the issue)
- [node-acme-client 5.3](https://github.com/publishlab/node-acme-client) — Simple, unopinionated ACME client. (summary from the issue)
- [Got 14.2](https://github.com/sindresorhus/got) — Human-friendly HTTP request library. (summary from the issue)
- [Pino 8.18](https://github.com/pinojs/pino) — Fast JSON logger. (summary from the issue)

## Packages and tools

- [Wasp](https://wasp-lang.dev/) — Full-stack framework for React, Node and Prisma with an Open SaaS starter. · area: web-frameworks
- [noblox.js](https://www.npmjs.com/package/noblox.js) — Roblox API wrapper, impersonated by a malicious package. · area: utilities
- [Deno](https://deno.com/blog/v1.40) — JavaScript runtime; 1.40 adds Temporal and decorators. · area: runtime
- [commander](https://github.com/tj/commander.js/releases/tag/v12.0.0) — CLI framework; 12.0 released. · area: cli-terminal
- [next](https://www.npmjs.com/package/next) — React framework; route handlers can stream files. · area: frontend-ui
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM used with Astra's JSON API for vector search. · area: databases-orms
- [DataStax Astra](https://www.datastax.com/products/datastax-astra) — Cloud vector database. · area: databases-orms
- [marked](https://marked.js.org/) — Markdown compiler; 12.0 follows CommonMark 0.31.2. · area: utilities
- [meow](https://github.com/sindresorhus/meow) — CLI app helper; 13.2 released. · area: cli-terminal
- [merge-streams](https://github.com/sindresorhus/merge-streams) — Merge several streams into one. · area: utilities
- [Neutralinojs](https://neutralino.js.org/) — Lightweight cross-platform desktop apps; 5.0 released. · area: frontend-ui
- [pkg-tools](https://github.com/pkg-tools/pkg-tools) — Typed build toolchain over unbuild; 1.0 released. · area: build-tooling
- [unbuild](https://github.com/unjs/unbuild) — Unified JavaScript build system. · area: build-tooling
- [mikro-orm](https://github.com/mikro-orm/mikro-orm/releases/tag/v6.1.0) — TypeScript ORM; 6.1 released. · area: databases-orms
- [query-string](https://github.com/sindresorhus/query-string) — URL query string parsing; 8.2 released. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 9.4 bundles SQLite 3.45.1. · area: databases-orms
- [nvm-desktop](https://github.com/1111mp/nvm-desktop) — Desktop Node version manager; 3.0 released. · area: devops-infra
- [xero-node](https://github.com/XeroAPI/xero-node) — Xero accounting SDK; 5.0 released. · area: utilities
- [gaxios](https://github.com/googleapis/gaxios) — HTTP client on node-fetch; 6.2 released. · area: http-networking
- [bson](https://github.com/mongodb/js-bson/releases/tag/v6.3.0) — BSON parser; 6.3 released. · area: databases-orms
- [acme-client](https://github.com/publishlab/node-acme-client) — ACME (Let's Encrypt) client; 5.3 released. · area: security
- [got](https://github.com/sindresorhus/got) — HTTP request library; 14.2 released. · area: http-networking
- [pino](https://github.com/pinojs/pino) — JSON logger; 8.18 released. · area: observability

## Worth learning next

- CLI design conventions from clig.dev: exit codes, stdout vs stderr, flags and help output.
- How typosquatting and impersonation attacks on npm work and how to detect them.
- Vector search basics with embeddings, applied from Node.

## Source

- Issue on the web: https://nodeweekly.com/issues/520
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18d7fb1e917af617)
