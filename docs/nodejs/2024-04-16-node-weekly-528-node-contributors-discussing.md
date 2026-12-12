---
title: "Node Weekly #528: What Node's contributors have been discussing"
source: "Node Weekly"
date: 2024-04-16
topic: nodejs
tags: [node-weekly, collaboration-summit, profiling, security-releases, cli-tools, performance]
link: "https://nodeweekly.com/issues/528"
gmail_thread: "18ee72043febee87"
---

## Summary

Joyee Cheung's trip report from the Node.js Collaboration Summit in London covers the HTTP stack, `node --run`, ES modules and package management. The issue also explains profiling Node with Chrome's Performance panel (as the old JS Profiler goes away), the `perf_hooks` performance API, building a CLI with oclif, and the April 10 security releases fixing a Windows command injection bug, plus Biome 1.7, Madge 7 and MikroORM 6.2.

## Key takeaways

- The London collaboration summit discussed Node's HTTP stack, a built-in `node --run` task runner, ES modules and package management.
- Chrome 124 removes the old JavaScript Profiler; profile Node through the Performance panel instead.
- `perf_hooks` implements a subset of W3C Web Performance APIs plus Node-specific measurements.
- Update to 18.20.2, 20.12.2 or 21.7.3, which mainly fix a command injection vulnerability on Windows.
- Biome 1.7 makes migrating from ESLint and Prettier easier.
- MikroORM 6.2 adds Microsoft SQL Server and libSQL support.
- Madge 7.0 graphs module dependencies and detects circular imports.

## Links

- [A Trip Report from the Latest Node.js Collaboration Summit](https://nodejs.org/en/blog/events/collab-summit-2024-london) — Joyee Cheung summarises the London summit's discussions. (summary from the issue)
- [Profiling Node Performance with Chrome's Performance Panel](https://developer.chrome.com/docs/devtools/performance/nodejs) — How to profile Node in the DevTools Performance panel. (summary from the issue)
- [Chrome blog: profiling CPU](https://developer.chrome.com/blog/profiling-cpu) — Background on the removal of the old JS Profiler. (summary from the issue)
- [An Introduction to the Node.js Performance API](https://betterstack.com/community/guides/scaling-nodejs/performance-apis/) — Stanley Ulili's guide to `perf_hooks`. (summary from the issue)
- [perf_hooks docs](https://nodejs.org/api/perf_hooks.html) — Node's performance measurement API reference. (summary from the issue)
- [Building a CLI from Scratch with TypeScript and oclif](https://www.joshcanhelp.com/oclif/) — Josh Cunningham builds a working CLI with Salesforce's oclif. (summary from the issue)
- [oclif](https://oclif.io/) — The oclif CLI framework. (summary from the issue)
- [The April 10 Node.js Security Releases](https://nodejs.org/en/blog/vulnerability/april-2024-security-releases-2) — Mainly fixes a command injection issue on Windows. (summary from the issue)
- [Node v18.20.2](https://nodejs.org/en/blog/release/v18.20.2) — LTS security release. (summary from the issue)
- [Node v20.12.2](https://nodejs.org/en/blog/release/v20.12.2) — LTS security release. (summary from the issue)
- [Node v21.7.3](https://nodejs.org/en/blog/release/v21.7.3) — Current-line security release. (summary from the issue)

### In brief

- [Hacker News: Node.js vs the .NET Core ecosystem](https://news.ycombinator.com/item?id=40014102) — Discussion thread comparing the two ecosystems. (summary from the issue)
- [Hacker News: earlier Node vs .NET discussion](https://news.ycombinator.com/item?id=13034904) — A similar thread from eight years earlier. (summary from the issue)
- [Keeping up with the Node-ish ecosystem](https://www.mux.com/blog/keeping-up-with-the-node-ish-ecosystem) — Mux on modernising its Node SDK and supporting other runtimes. (summary from the issue)
- [How we built JSR](https://deno.com/blog/how-we-built-jsr) — Luca Casonato explains how Deno built the JSR registry. (summary from the issue)
- [Biome v1.7](https://biomejs.dev/blog/biome-v1-7/) — Biome release easing migration from ESLint and Prettier. (summary from the issue)

### Articles

- [Nine Docker Pro-Tips for Node Developers](https://snyk.io/blog/nine-docker-pro-tips-node-js-developers/) — Liran Tal's Docker tips for Node apps. (summary from the issue)
- [How I Reduced Database Load with Bloom Filters in Redis](https://implementing.substack.com/p/reduce-database-load-by-bloom-filters) — Using Redis Bloom filters to skip unnecessary database lookups. (summary from the issue)
- [How to Capture Node's Garbage Collection Traces](https://blog.gceasy.io/2024/04/03/how-to-capture-node-js-garbage-collection-traces/) — Capturing GC traces from Node for analysis. (summary from the issue)

### Code and tools

- [Catena](https://github.com/sonic-technology/catena) — tRPC-inspired type-safe API layer for existing Express code. (summary from the issue)
- [MikroORM 6.2](https://mikro-orm.io/blog/mikro-orm-6-2-released) — Adds SQL Server and libSQL support and better types for custom types. (summary from the issue)
- [Madge 7.0](https://github.com/pahen/madge) — Builds graphs of module dependencies and finds circular dependencies. (summary from the issue)
- [Modern Errors 7.0](https://github.com/ehmicky/modern-errors) — Create, wrap and aggregate error classes, with plugins for reporting and stack traces. (summary from the issue)

### Releases

- [iCal.js 2.0](https://github.com/kewisch/ical.js) — Parser for ICS and vCard. (summary from the issue)
- [better-sqlite3 9.5](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node, now SQLite 3.45.2. (summary from the issue)
- [SQLite 3.45.2 release log](https://sqlite.org/releaselog/3_45_2.html) — Changes in the bundled SQLite version. (summary from the issue)
- [better-sqlite3-multiple-ciphers 9.5](https://github.com/m4heshd/better-sqlite3-multiple-ciphers) — better-sqlite3 fork with encryption cipher support. (summary from the issue)
- [Slonik 40.2.5](https://github.com/gajus/slonik) — Type-safe Postgres client. (summary from the issue)
- [JZZ 1.8.2](https://jazz-soft.net/doc/JZZ/) — MIDI library for Node and browsers. (summary from the issue)
- [Strapi 4.23](https://github.com/strapi/strapi/releases/tag/v4.23.0) — Popular Node headless CMS release. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/vulnerability/april-2024-security-releases-2) — Runtime; 18.20.2, 20.12.2 and 21.7.3 fix a Windows command injection. · area: runtime
- [Chrome DevTools](https://developer.chrome.com/docs/devtools/performance/nodejs) — Performance panel now the way to profile Node. · area: observability
- [perf_hooks](https://nodejs.org/api/perf_hooks.html) — Node's built-in performance measurement API. · area: observability
- [oclif](https://oclif.io/) — Salesforce's CLI framework. · area: cli-terminal
- [JSR](https://deno.com/blog/how-we-built-jsr) — TypeScript-first registry. · area: build-tooling
- [Biome](https://biomejs.dev/blog/biome-v1-7/) — Linter and formatter; 1.7 eases ESLint and Prettier migration. · area: build-tooling
- [catena](https://github.com/sonic-technology/catena) — Type-safe APIs on Express. · area: web-frameworks
- [mikro-orm](https://mikro-orm.io/blog/mikro-orm-6-2-released) — TypeScript ORM; 6.2 adds SQL Server and libSQL. · area: databases-orms
- [madge](https://github.com/pahen/madge) — Dependency graphs and circular import detection; 7.0 released. · area: build-tooling
- [modern-errors](https://github.com/ehmicky/modern-errors) — Error class handling; 7.0 released. · area: utilities
- [ical.js](https://github.com/kewisch/ical.js) — ICS and vCard parser; 2.0 released. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 9.5 bundles SQLite 3.45.2. · area: databases-orms
- [better-sqlite3-multiple-ciphers](https://github.com/m4heshd/better-sqlite3-multiple-ciphers) — Encrypted SQLite fork; 9.5 released. · area: databases-orms
- [slonik](https://github.com/gajus/slonik) — Postgres client; 40.2.5 released. · area: databases-orms
- [JZZ](https://jazz-soft.net/doc/JZZ/) — MIDI library; 1.8.2 released. · area: utilities
- [strapi](https://github.com/strapi/strapi/releases/tag/v4.23.0) — Headless CMS; 4.23 released. · area: web-frameworks

## Worth learning next

- CPU profiling a Node service with the DevTools Performance panel and reading flame charts.
- Bloom filters as a cache-miss guard in front of a database.
- Measuring code paths with `performance.mark` and `performance.measure`.

## Source

- Issue on the web: https://nodeweekly.com/issues/528
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18ee72043febee87)
