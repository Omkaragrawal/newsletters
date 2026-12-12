---
title: "Node Weekly #424: Writing an SD card driver in TypeScript"
source: "Node Weekly"
date: 2022-02-10
topic: nodejs
tags: [node-weekly, orms, nodejs-releases, message-queues, deno]
link: "https://nodeweekly.com/issues/424"
gmail_thread: "17ee45c195b96ada"
---

## Summary

MikroORM 5 arrived with stricter typing, validation and schema diffing, alongside Pintora, a text-to-diagram library that needs no headless browser. Node 16.14.0 LTS brought experimental import assertions, Spectron was deprecated, and hardware-level JavaScript showed up in a printer driver and an SPI SD-card driver written in TypeScript.

## Key takeaways

- MikroORM 5 (Data Mapper ORM for SQL and NoSQL) improves type safety and adds validations, migrations and schema diffing.
- Node 16.14.0 LTS adds experimental support for the import assertions proposal (for example importing JSON).
- Google Cloud's client libraries have put Node 10 into maintenance mode and recommend Node 12 or later.
- Spectron, the Electron testing tool, is officially deprecated; plan a move to another E2E tool for Electron apps.
- RedisSMQ 6.0 gives a Redis-backed message queue for Node, and zx 5.0 adds built-in YAML support to its shell-scripting toolkit.

## Links

- [Pintora: An Extensible Text-to-Diagram Rendering Library](https://github.com/hikerpig/pintora) — Mermaid-like diagram library with a different extension model that doesn't need a server-side headless browser. (summary from the issue)
- [MikroORM 5: Stricter, Safer, Smarter](https://itnext.io/mikro-orm-5-stricter-safer-smarter-b8412e84cca4) — Release post for the TypeScript Data Mapper ORM, covering better type safety, validation, migrations and schema diffing. (summary from the issue)
- [Build an API from Scratch with MikroORM and Express.js](https://blog.logrocket.com/build-api-from-scratch-using-mikroorm-node-js-express-js/) — Walkthrough that builds an API to show how to get started with MikroORM. (summary from the issue)

### In brief

- [Is npm a hotbed of malware?](https://thenewstack.io/is-npm-a-hotbed-of-malware/) — The New Stack weighs a WhiteSource report on malicious packages in the npm registry. (summary from the issue)
- [Google Cloud SDK moves Node.js 10 to maintenance mode](https://cloud.google.com/blog/products/application-development/google-cloud-sdk-moves-nodejs-10-to-maintenance-mode) — Google Cloud's client libraries now only maintain Node 10 support and recommend at least Node 12. (summary from the issue)
- [Spectron](https://github.com/electron-userland/spectron) — The Electron app testing tool, officially deprecated this month. (summary from the issue)
- [Spectron deprecation issue](https://github.com/electron-userland/spectron/issues/1045) — The GitHub issue explaining why Spectron is being deprecated. (summary from the issue)

### Articles

- [An Introduction to Deno: Is It Better than Node?](https://blog.appsignal.com/2022/02/09/an-introduction-to-deno-is-it-better-than-nodejs.html) — Overview of Deno's main features and where it leads or lags Node. (summary from the issue)
- [Node v16.14.0 (LTS) Released](https://nodejs.org/en/blog/release/v16.14.0/) — LTS release adding experimental support for the stage 3 import assertions proposal. (summary from the issue)
- [Writing a Printer Driver in JavaScript](https://kubesail.com/blog/2022-02-01-printer-driver-in-javascript) — Story of building a printer driver in JavaScript and what it took. (summary from the issue)
- [Writing a SPI SD-Card Driver in TypeScript](https://www.youtube.com/watch?v=SIIde33EZrA&t=233s) — Long Low Level JavaScript livestream that reads data from SD cards at the hardware level. (summary from the issue)

### Code & Tools

- [RegExr](https://regexr.com/) — Browser tool for building, debugging and testing regular expressions, with community patterns. (summary from the issue)
- [RedisSMQ 6.0](https://github.com/weyoss/redis-smq) — High-performance Redis-backed message queue for Node. (summary from the issue)
- [remix-electron](https://github.com/itsMapleLeaf/remix-electron) — Early integration for running a Remix app inside Electron. (summary from the issue)
- [zx 5.0](https://github.com/google/zx) — Google's JavaScript alternative to bash for scripts; 5.0 adds built-in YAML support. (summary from the issue)

## Packages and tools

- [pintora](https://github.com/hikerpig/pintora) — Extensible text-to-diagram renderer. · area: utilities
- [@mikro-orm/core](https://www.npmjs.com/package/@mikro-orm/core) — TypeScript Data Mapper ORM; v5 adds stricter types, validation, migrations and schema diffing. · area: databases-orms
- [express](https://www.npmjs.com/package/express) — Web framework used in the MikroORM API tutorial. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 16.14.0 LTS adds experimental import assertions. · area: runtime
- [spectron](https://github.com/electron-userland/spectron) — Electron app testing tool, now deprecated. · area: testing
- [RegExr](https://regexr.com/) — Online regex builder and tester. · area: utilities
- [redis-smq](https://github.com/weyoss/redis-smq) — Redis message queue for Node; 6.0 released. · area: messaging-queues
- [remix-electron](https://github.com/itsMapleLeaf/remix-electron) — Remix integration for Electron apps. · area: frontend-ui
- [zx](https://github.com/google/zx) — Shell scripting with JavaScript; 5.0 adds YAML support. · area: cli-terminal

## Worth learning next

- Data Mapper vs Active Record ORMs, using MikroORM as the example.
- Import assertions and how JSON modules work in ESM Node.
- Replacing Spectron with Playwright's Electron support.

## Source

- Issue on the web: https://nodeweekly.com/issues/424
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ee45c195b96ada)
