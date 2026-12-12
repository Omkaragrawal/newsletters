---
title: "Node Weekly #449: A new way to query your dependencies."
source: "Node Weekly"
date: 2022-08-04
topic: nodejs
tags: [node-weekly, npm, electron, job-queues, docker]
link: "https://nodeweekly.com/issues/449"
gmail_thread: "18269d07309b7224"
---

## Summary

npm 8.16 introduces `npm query`, which filters a project's dependency tree with CSS-like selectors. Electron 20 updates Chromium, V8 and Node and turns on the V8 memory cage, which affects native modules. The rest of the issue covers Node tooling pain points, caching node_modules for Docker in CI, a JWT auth system tutorial, and tools such as pg-boss 8 and Nativefier.

## Key takeaways

- `npm query` (npm 8.16.0+) selects dependencies with CSS-like selectors, useful for audits such as finding packages with install scripts.
- Electron 20 enables the V8 Memory Cage, so native modules that use external buffers may need changes.
- When caching node_modules for Docker CI, don't build native dependencies on one Linux distro and copy them into an image based on another.
- pg-boss 8 uses Postgres `SKIP LOCKED` for job queues, requires Node 14+ and reuses database connections.
- Nativefier wraps any website into an Electron desktop app for Windows, macOS and Linux.
- Quick releases include Stripe Node 10.0, mikro-orm 5.3, nodejs-firestore 6.0 and cron-parser 4.6.

## Links

### Top stories

- [Introducing the New npm Dependency Selector Syntax](https://github.blog/changelog/2022-08-03-introducing-the-new-npm-dependency-selector-syntax/) — GitHub's changelog for the `npm query` command in npm 8.16.0, which filters dependencies with CSS-like selectors. (summary from the issue)
- [Electron 20 Released](https://www.electronjs.org/blog/electron-20-0) — Updates Chromium, V8 and Node, adds Windows dark mode and floating windows, and introduces the V8 Memory Cage that affects native modules. (summary from the issue)

### Articles

- [The Node Ecosystem (Still) Has Tooling Problems](https://maxleiter.com/blog/node-has-tooling-problems) — A short opinion piece arguing Node has many tooling options and problems, but usually at least one workable solution. (summary from the issue)
- [Now He Made a Multiplayer Game in Microsoft Word..](https://www.youtube.com/watch?v=87nzxrRFq8U) — A video showing a multiplayer game built inside Microsoft Word. (summary from the issue)
- [A DIY node_modules Cache for Docker in Your CI](https://remelehane.dev/posts/diy-node-cache-for-docker-ci/) — A guide to caching node_modules for Docker builds in CI, warning against building dependencies on one distro and copying them to another. (summary from the issue)
- [Making a Functional Authentication and Authorization System using JWTs](https://blog.devsbunker.com/01_auth_system/index.html) — A tutorial on building a working JWT-based auth system. (summary from the issue)
- [Scraping Google Maps Reviews with Node](https://dev.to/serpapi/web-scraping-google-maps-reviews-with-nodejs-328g) — Mikhail Zub shows how to collect Google Maps reviews with Node. (summary from the issue)

### Code and tools

- [colorgrad](https://github.com/mazznoer/colorgrad-js) — A Rust-powered (via WebAssembly) colour gradient library for Node and the browser. (summary from the issue)
- [colorgrad demo](https://mazznoer.github.io/colorgrad-js/) — A live demo of the gradients. (summary from the issue)
- [pg-boss 8.0](https://github.com/timgit/pg-boss) — A Postgres-backed job queue built on `SKIP LOCKED`; v8 needs Node 14+ and reuses connections. (summary from the issue)
- [Nativefier](https://github.com/nativefier/nativefier) — Uses Electron to turn any web page into a desktop app for Windows, macOS and Linux. (summary from the issue)
- [Awesome SaaS Boilerplates](https://github.com/smirnov-am/awesome-saas-boilerplates) — A curated list of SaaS starter apps for many stacks, including plenty of Node options. (summary from the issue)

### Quick releases

- [create-dmg 5.4](https://github.com/sindresorhus/create-dmg) — Creates polished DMG installers for macOS apps. (summary from the issue)
- [nodejs-firestore 6.0](https://github.com/googleapis/nodejs-firestore) — Node client for Google Cloud Firestore. (summary from the issue)
- [Stripe Node 10.0](https://github.com/stripe/stripe-node) — Node library for the Stripe API. (summary from the issue)
- [mikro-orm 5.3](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM based on the Data Mapper pattern. (summary from the issue)
- [node-json-db 2.0](https://github.com/Belphemur/node-json-db) — A simple file-based JSON database. (summary from the issue)
- [cron-parser 4.6](https://github.com/harrisiirak/cron-parser) — Parses cron schedule expressions. (summary from the issue)

## Packages and tools

- [npm](https://github.com/npm/cli) — Package manager; 8.16 adds `npm query` with CSS-like dependency selectors. · area: build-tooling
- [Electron](https://www.electronjs.org/) — Desktop app framework; 20 updates Chromium, V8 and Node and enables the V8 memory cage. · area: frontend-ui
- [colorgrad](https://github.com/mazznoer/colorgrad-js) — Rust/WASM colour gradient library. · area: utilities
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres job queue; 8.0 needs Node 14+ and reuses connections. · area: messaging-queues
- [nativefier](https://github.com/nativefier/nativefier) — Wraps websites into Electron desktop apps. · area: frontend-ui
- [create-dmg](https://github.com/sindresorhus/create-dmg) — Builds macOS DMG installers; 5.4 released. · area: build-tooling
- [@google-cloud/firestore](https://github.com/googleapis/nodejs-firestore) — Firestore client for Node; 6.0 released. · area: databases-orms
- [stripe](https://github.com/stripe/stripe-node) — Stripe API library; 10.0 released. · area: http-networking
- [mikro-orm](https://github.com/mikro-orm/mikro-orm) — TypeScript Data Mapper ORM; 5.3 released. · area: databases-orms
- [node-json-db](https://github.com/Belphemur/node-json-db) — File-based JSON database; 2.0 released. · area: databases-orms
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron expression parser; 4.6 released. · area: utilities

## Worth learning next

- Using `npm query` in CI to flag dependencies with install scripts or unwanted licences.
- Postgres `SKIP LOCKED` as a job-queue primitive versus Redis-based queues.

## Source

- Issue on the web: https://nodeweekly.com/issues/449
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18269d07309b7224)
