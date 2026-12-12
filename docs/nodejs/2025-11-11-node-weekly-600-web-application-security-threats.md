---
title: "Node Weekly #600: Ten top web application security threats"
source: "Node Weekly"
date: 2025-11-11
topic: nodejs
tags: [node-weekly, security, npm, pnpm, owasp]
link: "https://nodeweekly.com/issues/600"
gmail_thread: "19a7434e4f9b7deb"
---

## Summary

The Node.js project's security best practices guide covers ten major attack vectors, from networking weaknesses and timing attacks to supply-chain attacks and monkey-patched intrinsics, and OWASP has a release candidate of its 2025 Top Ten. pnpm 10.21 adds a `trustPolicy` that blocks installs when a package's trust level drops, and npm has disabled classic token creation. The issue also features Matteo Collina's State of Node.js 2025 talk, error chaining with `cause`, CQRS in NestJS, Umami 3.0 and MongoDB driver 7.0.

## Key takeaways

- Node's official security guide covers ten threat areas, including supply chain, timing attacks and prototype/intrinsic tampering.
- OWASP Top Ten 2025 is out as a release candidate.
- pnpm 10.21's `trustPolicy` refuses installs when a package's trust level falls (for example losing provenance), and pnpm can auto-install a Node version a dependency needs.
- npm classic tokens can no longer be created; existing ones stop working by February 2026 at the latest.
- Use `new Error(msg, { cause })` to chain errors and keep the original context.
- MongoDB Node driver 7.0 and pg-boss 12 (now ESM) are majors that need upgrade changes.

## Links

- [Node.js Security Best Practices](https://nodejs.org/en/learn/getting-started/security-best-practices) — The project's guide to mitigating ten major security vectors, from network weaknesses to supply chain and monkey patching. (summary from the issue)
- [Awesome Node.js Security](https://github.com/lirantal/awesome-nodejs-security) — A curated resource list with a timeline of notable Node security incidents. (summary from the issue)
- [OWASP Top Ten 2025 (RC)](https://owasp.org/Top10/2025/0x00_2025-Introduction/) — Release candidate of OWASP's top web application security risks for 2025. (summary from the issue)
- [pnpm 10.21](https://pnpm.io/blog/releases/10.21) — Auto-installs Node versions dependencies require and adds `trustPolicy` to block installs when trust drops. (summary from the issue)

### In brief

- [npm classic token creation disabled](https://github.blog/changelog/2025-11-05-npm-security-update-classic-token-creation-disabled-and-granular-token-changes/) — Classic tokens can't be created; existing ones work until February 2026 at the latest. (summary from the issue)
- [Testing npm libraries against Node daily builds](https://www.reddit.com/r/node/comments/1oprhaq/im_testing_npm_libs_against_nodecurrent_daily_so/) — A system that tests thousands of popular packages against the latest Node build. (summary from the issue)
- [Node compatibility dashboard report](https://github.com/whitestorm007/node-compatibility-dashboard/blob/main/report.md) — The latest results from that compatibility testing. (summary from the issue)
- [A pnpm feature worth knowing](https://bsky.app/profile/dr-axel.de/post/3m5bqgichos2b) — Axel Rauschmayer points out pnpm's built-in Node version management. (summary from the issue)
- [pnpm env](https://pnpm.io/cli/env) — The pnpm command for installing and managing Node versions. (summary from the issue)
- [Node.js 24 on Azure App Service for Linux](https://techcommunity.microsoft.com/blog/appsonazureblog/node-js-24-is-now-available-on-azure-app-service-for-linux/4468801) — Microsoft makes Node 24 available on App Service. (summary from the issue)

### Video and articles

- [The State of Node.js 2025 Explained by Matteo Collina](https://www.youtube.com/watch?v=IgSwJaheiGk) — A 30-minute talk on Node's popularity, releases, security, performance and permissions. (summary from the issue)
- [Error Chaining in JS with Error and cause](https://allthingssmitty.com/2025/11/10/error-chaining-in-javascript-cleaner-debugging-with-error-cause/) — Using the `cause` option to chain errors for easier debugging. (summary from the issue)
- [Building NestJS Applications Following the CQRS Model](https://www.telerik.com/blogs/building-nestjs-applications-following-the-cqrs-model) — Structuring a NestJS app with command and query separation. (summary from the issue)
- [Zod + TypeScript: Schema Validation Made Easy](https://www.telerik.com/blogs/zod-typescript-schema-validation-made-easy) — An introduction to validating data with Zod. (summary from the issue)

### Code and tools

- [Umami 3.0 release](https://github.com/umami-software/umami/releases/tag/v3.0.0) — Self-hosted, privacy-focused analytics built in Node, an alternative to Google Analytics. (summary from the issue)
- [Umami features](https://umami.is/features) — Feature list of the analytics tool. (summary from the issue)
- [Plausible Analytics](https://github.com/plausible/analytics) — Another privacy-focused analytics project the issue compares Umami with. (summary from the issue)
- [Tasuku](https://github.com/privatenumber/tasuku) — Minimal task runner that runs tasks in order with terminal progress. (summary from the issue)
- [fkill](https://github.com/sindresorhus/fkill) — Cross-platform process killing on macOS, Linux and Windows, now at 10.0. (summary from the issue)
- [CSSOM](https://github.com/acemir/CSSOM) — Pure JavaScript CSS parser with a partial CSS Object Model. (summary from the issue)
- [Render.js](https://github.com/anders94/render.js) — Pure JavaScript raytracer that reads the RenderMan format. (summary from the issue)
- [RenderMan Interface Specification](https://en.wikipedia.org/wiki/RenderMan_Interface_Specification) — Background on the scene description format Render.js reads. (summary from the issue)
- [MongoDB Node.js Driver 7.0 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v7.0.0) — New major of the official MongoDB driver. (summary from the issue)
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres driver with automatic connections, transactions and query generation, now at 12.3. (summary from the issue)
- [file-type 21.1 release](https://github.com/sindresorhus/file-type/releases/tag/v21.1.0) — Detects file types from data, now including `.tar.gz` and Windows registry files. (summary from the issue)
- [pg-boss 12.0 release](https://github.com/timgit/pg-boss/releases/tag/12.0.0) — Postgres job queue that has moved to ESM. (summary from the issue)
- [Repomix 1.9 release](https://github.com/yamadashy/repomix/releases/tag/v1.9.0) — Packs a repository into one LLM-friendly file. (summary from the issue)
- [Fastify 5.6.2 release](https://github.com/fastify/fastify/releases/tag/v5.6.2) — Patch release of the web framework. (summary from the issue)
- [Prisma 6.19 release](https://github.com/prisma/prisma/releases/tag/6.19.0) — New release of the TypeScript ORM. (summary from the issue)
- [node-mssql](https://github.com/tediousjs/node-mssql) — Microsoft SQL Server client, now at 12.1. (summary from the issue)

### Elsewhere in the ecosystem

- [KokoScript](https://watilde.github.io/KokoScript/) — A way to write JavaScript in Japanese. (summary from the issue)
- [Proxy-based trick for creating symbols](https://front-end.social/@leaverou/115455940452841916) — Lea Verou shows creating JavaScript symbols on demand with a Proxy. (summary from the issue)
- [TypeScript's rise in the AI era](https://github.blog/developer-skills/programming-languages-and-frameworks/typescripts-rise-in-the-ai-era-insights-from-lead-architect-anders-hejlsberg/) — GitHub interviews Anders Hejlsberg about TypeScript becoming GitHub's top language. (summary from the issue)
- [iongraph on the web](https://spidermonkey.dev/blog/2025/10/28/iongraph-web.html) — Mozilla's new interactive tools for visualising JS and Wasm compilation. (summary from the issue)
- [Embedding TypeScript with Hako](https://andrews.substack.com/p/embedding-typescript) — A WebAssembly-based way to embed JavaScript where Node can't run. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/learn/getting-started/security-best-practices) — Runtime; official security best practices guide published. · area: runtime
- [pnpm](https://pnpm.io/blog/releases/10.21) — Package manager; 10.21 adds trustPolicy and auto-installs required Node versions. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Registry has disabled classic token creation. · area: security
- [@nestjs/cqrs](https://www.npmjs.com/package/@nestjs/cqrs) — NestJS module for the CQRS pattern. · area: web-frameworks
- [zod](https://www.npmjs.com/package/zod) — TypeScript-first schema validation. · area: data-validation
- [Umami](https://github.com/umami-software/umami) — Self-hosted privacy-focused analytics; 3.0 released. · area: observability
- [Plausible Analytics](https://github.com/plausible/analytics) — Privacy-friendly web analytics, compared with Umami. · area: observability
- [tasuku](https://github.com/privatenumber/tasuku) — Minimal task runner with terminal progress. · area: cli-terminal
- [fkill](https://github.com/sindresorhus/fkill) — Cross-platform process killer; 10.0 released. · area: cli-terminal
- [CSSOM](https://github.com/acemir/CSSOM) — Pure JS CSS parser. · area: frontend-ui
- [render.js](https://github.com/anders94/render.js) — Pure JS raytracer with RenderMan input. · area: utilities
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 7.0 major released. · area: databases-orms
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres interface; 12.3 released. · area: databases-orms
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 21.1 adds .tar.gz and registry files. · area: utilities
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres job queue; 12.0 moves to ESM. · area: messaging-queues
- [Repomix](https://github.com/yamadashy/repomix) — Repo packer for LLMs; 1.9 released. · area: ai-llm
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.6.2 released. · area: web-frameworks
- [Prisma](https://github.com/prisma/prisma) — TypeScript ORM; 6.19 released. · area: databases-orms
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 12.1 released. · area: databases-orms
- [KokoScript](https://watilde.github.io/KokoScript/) — Write JavaScript in Japanese. · area: utilities
- [Hako](https://andrews.substack.com/p/embedding-typescript) — WebAssembly-based embeddable JavaScript engine. · area: runtime

## Worth learning next

- Walk through Node's security best practices and OWASP Top Ten 2025 against an existing Express/Nest service.
- Applying CQRS in NestJS for write-heavy financial workflows.
- Consistent error chaining with `cause` in service layers and logs.

## Source

- Issue on the web: https://nodeweekly.com/issues/600
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19a7434e4f9b7deb)
