---
title: "Node Weekly #398: A super easy way to get local TLS certs automatically"
source: "Node Weekly"
date: 2021-07-22
topic: nodejs
tags: [node-weekly, node-red, async-hooks, tls, job-queues]
link: "https://nodeweekly.com/issues/398"
gmail_thread: "17acec0a33a3c6e8"
---

## Summary

Node-RED 2.0 arrives with upgraded dependencies and a better optional editor, and the Node team asks how developers use async_hooks so it can design better abstractions. The issue also highlights devcert for local TLS certificates, V8 9.2 with the new `at()` method, and tools such as fnm, Bull and ncc.

## Key takeaways

- Node-RED 2.0 drops old Node versions, upgrades dependencies and adds an optional improved text editor.
- The Node core team is surveying `async_hooks` use cases; if you rely on it, tell them, since the API may be replaced by higher-level ones.
- devcert creates a local root authority and issues trusted certificates for development HTTPS automatically.
- V8 9.2's most useful change is `at()` on Array, TypedArray and String, which accepts negative indexes.
- fnm is a fast Node version manager rewritten in Rust; ncc bundles a Node project, including TypeScript and binary addons, into one file.
- Bull is a Redis-backed job queue focused on stability and atomic operations.

## Links

### Top stories

- [Node-RED 2.0 Released](https://nodered.org/blog/2021/07/20/version-2-0-released) — The low-code tool for wiring services and IoT devices upgrades dependencies, drops old Node versions and adds an optional better editor. (summary from the issue)
- [What Use Cases Exist for async_hooks?](https://nodejs.medium.com/what-use-cases-exist-for-async-hooks-6eab74d7eefd) — The Node team asks developers how they use the low-level async_hooks API to guide higher-level replacements. (summary from the issue)
- [devcert: Development SSL/TLS Certificates Made Easy](https://www.npmjs.com/package/devcert) — A package that sets up its own root authority and issues local development certificates automatically. (summary from the issue)
- [V8 Release v9.2](https://v8.dev/blog/v8-release-92) — A fairly small V8 update whose main practical addition is the `at` method. (summary from the issue)
- [The at() method](https://v8.dev/features/at-method) — V8's feature explainer for relative indexing on arrays, typed arrays and strings. (summary from the issue)
- [How To Make a Raspberry Pi Night Vision Security Camera](https://www.youtube.com/watch?v=FQMbKItnTh8) — A seven-minute screencast combining Node, Python and hardware. (summary from the issue)
- [Notion API: Getting Started with Notion's JavaScript SDK](https://www.sitepoint.com/notion-api-javascript-sdk/) — A getting-started guide to Notion's JavaScript SDK. (summary from the issue)

### Code and tools

- [fnm](https://github.com/Schniz/fnm) — Fast Node.js version manager, now built in Rust instead of ReasonML. (summary from the issue)
- [Unique Names Generator](https://github.com/andreasonny83/unique-names-generator) — Tree-shakeable package that generates random, memorable name strings. (summary from the issue)
- [Bull](https://github.com/OptimalBits/bull) — Redis-based job queue for Node focused on performance, stability and atomicity. (summary from the issue)
- [Bull guide](https://optimalbits.github.io/bull/) — The usage guide for Bull. (summary from the issue)
- [ncc](https://github.com/vercel/ncc) — Vercel's compiler that packs a Node project into a single file, with TypeScript, binary addon and dynamic require support. (summary from the issue)
- [Mineflayer](https://github.com/PrismarineJS/mineflayer) — High-level API for Minecraft bots that track entities, query the world, dig and build. (summary from the issue)
- [IMAP API](https://imapapi.com/) — Self-hosted app that exposes IMAP accounts through a REST API with webhooks; AGPL with a paid MIT option. (summary from the issue)
- [Nativefier](https://github.com/nativefier/nativefier) — Wraps any website as an Electron desktop app for Windows, macOS and Linux. (summary from the issue)
- [Convict 6.2](https://github.com/mozilla/node-convict) — Mozilla's configuration library with schema validation for projects with many collaborators. (summary from the issue)
- [node-ytdl-core](https://github.com/fent/node-ytdl-core) — A YouTube video downloader for Node. (summary from the issue)

## Packages and tools

- [node-red](https://www.npmjs.com/package/node-red) — Low-code flow tool for services and IoT; 2.0 released. · area: utilities
- [devcert](https://www.npmjs.com/package/devcert) — Automatic local development TLS certificates. · area: security
- [V8](https://v8.dev/) — JavaScript engine; 9.2 adds the at() method. · area: runtime
- [@notionhq/client](https://www.npmjs.com/package/@notionhq/client) — Notion's official JavaScript SDK. · area: utilities
- [fnm](https://github.com/Schniz/fnm) — Rust-based Node version manager. · area: devops-infra
- [unique-names-generator](https://github.com/andreasonny83/unique-names-generator) — Random memorable name generator. · area: utilities
- [bull](https://github.com/OptimalBits/bull) — Redis-based job queue. · area: messaging-queues
- [@vercel/ncc](https://github.com/vercel/ncc) — Compiles a Node project into one file. · area: build-tooling
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bot API. · area: utilities
- [IMAP API](https://imapapi.com/) — REST API over IMAP accounts. · area: http-networking
- [nativefier](https://github.com/nativefier/nativefier) — Turns web pages into Electron desktop apps. · area: frontend-ui
- [convict](https://github.com/mozilla/node-convict) — Validated configuration management; 6.2. · area: utilities
- [ytdl-core](https://github.com/fent/node-ytdl-core) — YouTube video downloader. · area: utilities

## Worth learning next

- AsyncLocalStorage and what it replaces from raw async_hooks.
- Background job design with a Redis-backed queue such as Bull.

## Source

- Issue on the web: https://nodeweekly.com/issues/398
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17acec0a33a3c6e8)
