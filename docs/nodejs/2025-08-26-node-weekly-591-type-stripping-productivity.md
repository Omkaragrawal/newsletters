---
title: "Node Weekly #591: The productivity benefits from type stripping"
source: "Node Weekly"
date: 2025-08-26
topic: nodejs
tags: [node-weekly, typescript, type-stripping, performance, monorepo]
link: "https://nodeweekly.com/issues/591"
gmail_thread: "198e755337a2cb92"
---

## Summary

Calm's engineering team explains how they moved a Rush.js monorepo to Node's built-in type stripping and what it gained them, and Marvin Hagemeister shows how the semver library used by every package manager could be made about 33x faster. The issue also covers Bun 1.2.21's Bun.SQL, ESLint's new multithreaded linting, Next.js 15.5's stable Node middleware runtime, AOT compilation to kill Lambda cold starts, and tools including ImageJS 1.0 and a Minecraft MCP server.

## Key takeaways

- Node 22.18+ strips TypeScript types by default, which let Calm drop a build step across a large monorepo.
- The semver package that npm, yarn and pnpm rely on has large, fixable performance overheads (about 33x headroom in one analysis).
- ESLint 9.34 adds multithreaded linting, a big potential win on large codebases.
- Bun 1.2.21 adds Bun.SQL for MySQL, SQLite and Postgres and a roughly 500x faster `postMessage(string)`.
- Next.js 15.5 makes the Node.js middleware runtime stable; Vercel's Node functions accept fetch-style web handlers.
- Faker 10 is ESM-only; pg-promise 12 drops custom promise libraries for native promises.

## Links

- [How We Migrated Our Rush.js Monorepo to Node Type Stripping](https://blog.calm.com/engineering/how-we-migrated-our-rushjs-monorepo-to-node-type-stripping) — Calm describes the move to native type stripping, the problems hit and the results. (summary from the issue)
- [Node v22.18.0 release notes](https://nodejs.org/en/blog/release/v22.18.0) — The LTS release that turned type stripping on by default. (summary from the issue)
- [Running TypeScript natively](https://nodejs.org/en/learn/typescript/run-natively) — Node's guide to running `.ts` files directly. (summary from the issue)
- [Speeding Up the JavaScript Ecosystem: Semver](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-12/) — Shows how the semver library behind npm, yarn and pnpm could be made about 33x faster. (summary from the issue)

### In brief

- [Bun v1.2.21](https://bun.com/blog/bun-v1.2.21) — Adds Bun.SQL for MySQL, SQLite and Postgres and a much faster string `postMessage`. (summary from the issue)
- [How Bun made postMessage(string) 500x faster](https://bun.com/blog/how-we-made-postMessage-string-500x-faster) — The engineering behind the `postMessage` speed-up. (summary from the issue)
- [ESLint multithreaded linting](https://eslint.org/blog/2025/08/multithread-linting/) — ESLint 9.34 can lint files in parallel threads. (summary from the issue)
- [Node.js Vercel Functions support fetch web handlers](https://vercel.com/changelog/node-js-vercel-functions-now-support-fetch-web-handlers) — Vercel's Node runtime now accepts fetch-style handler exports. (summary from the issue)
- [Next.js 15.5](https://nextjs.org/blog/next-15-5) — Brings stable support for the Node.js middleware runtime. (summary from the issue)

### Articles

- [Eliminating JavaScript Cold Starts on AWS Lambda](https://goose.icu/lambda/) — An experimental look at using the Porffor AOT compiler for near-instant Lambda startup. (summary from the issue)
- [Understanding Promise.any()](https://allthingssmitty.com/2025/08/25/understanding-promise-any-when-one-success-is-enough/) — How `Promise.any()` resolves as soon as one promise fulfils. (summary from the issue)
- [Unit Formatting with Intl in JavaScript](https://www.raymondcamden.com/2025/08/22/unit-formatting-with-intl-in-javascript) — Formatting units with the built-in Intl API. (summary from the issue)
- [Promises from the Ground Up](https://www.joshwcomeau.com/javascript/promises/) — A beginner-to-intermediate guide to how promises work. (summary from the issue)

### Code and tools

- [Cronicle](https://cronicle.net/) — Distributed task scheduler and runner with a web UI, built in Node. (summary from the issue)
- [ImageJS 1.0](https://docs.image-js.org/blog/releases/1.0/) — Image processing library for Node and browsers; 1.0 adds TypeScript support. (summary from the issue)
- [ImageJS features](https://docs.image-js.org/docs/Features/) — The list of supported image operations. (summary from the issue)
- [google-spreadsheet 5.0](https://theoephraim.github.io/node-google-spreadsheet/) — Google Sheets API wrapper working at cell, row, sheet or document level, with several auth options. (summary from the issue)
- [Minecraft MCP Server](https://github.com/yuniko-software/minecraft-mcp-server) — MCP server, built on Mineflayer, that lets an LLM control Minecraft bots. (summary from the issue)
- [Repomix 1.4 release](https://github.com/yamadashy/repomix/releases/tag/v1.4.0) — Repo packer for LLMs, now including commit history. (summary from the issue)
- [pg-promise 12.0 release](https://github.com/vitaly-t/pg-promise/releases/tag/12.0.0) — Postgres interface that now uses only native promises. (summary from the issue)
- [yoctocolors](https://github.com/sindresorhus/yoctocolors) — Tiny terminal colouring library, a smaller alternative to Chalk. (summary from the issue)
- [Faker 10.0 release](https://github.com/faker-js/faker/releases/tag/v10.0.0) — Fake data generator, now ESM-only. (summary from the issue)
- [Sidequest.js](https://sidequestjs.com/) — Background job processor for Node, now at 1.6. (summary from the issue)
- [Secretlint 11.2 release](https://github.com/secretlint/secretlint/releases/tag/v11.2.0) — Prevents committing credentials and secrets. (summary from the issue)
- [OpenAI Node 5.15 release](https://github.com/openai/openai-node/releases/tag/v5.15.0) — Official OpenAI library. (summary from the issue)
- [InversifyJS 7.9 release](https://github.com/inversify/InversifyJS/releases/tag/v7.9.0) — Lightweight IoC container. (summary from the issue)
- [ssh2](https://github.com/mscdex/ssh2) — Pure JavaScript SSH2 client and server modules. (summary from the issue)
- [pnpm 10.15](https://pnpm.io/blog/releases/10.15) — New release of the disk-efficient package manager. (summary from the issue)
- [Undici 7.15 release](https://github.com/nodejs/undici/releases/tag/v7.15.0) — Node's HTTP client library. (summary from the issue)

### Elsewhere in the ecosystem

- [Big O](https://samwho.dev/big-o/) — Sam Rose's illustrated introduction to Big O notation with JavaScript examples. (summary from the issue)
- [Minification Benchmarks](https://github.com/privatenumber/minification-benchmarks) — Regularly updated comparison of JavaScript minifiers, now including cminify. (summary from the issue)
- [Rolling the dice with CSS random()](https://webkit.org/blog/17285/rolling-the-dice-with-css-random/) — WebKit introduces a CSS `random()` function in Safari Technology Preview. (summary from the issue)
- [AWS in 2025: the stuff you think you know that's now wrong](https://www.lastweekinaws.com/blog/aws-in-2025-the-stuff-you-think-you-know-thats-now-wrong/) — A list of outdated AWS assumptions. (summary from the issue)
- [An illustrated guide to OAuth](https://www.ducktyped.org/p/an-illustrated-guide-to-oauth) — Visual walkthrough of how OAuth works. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; type stripping on by default since 22.18. · area: runtime
- [Rush](https://www.npmjs.com/package/@microsoft/rush) — Monorepo manager migrated to native type stripping in Calm's case study. · area: build-tooling
- [semver](https://www.npmjs.com/package/semver) — Version parsing used by package managers, with large speed-up potential. · area: utilities
- [Bun](https://bun.com/) — JavaScript runtime; 1.2.21 adds Bun.SQL for MySQL, SQLite and Postgres. · area: runtime
- [ESLint](https://eslint.org/) — Linter; 9.34 adds multithreaded linting. · area: build-tooling
- [Next.js](https://nextjs.org/blog/next-15-5) — React framework; 15.5 stabilises the Node middleware runtime. · area: web-frameworks
- [Porffor](https://porffor.dev/) — Experimental ahead-of-time JavaScript compiler with fast startup. · area: runtime
- [Cronicle](https://github.com/jhuckaby/Cronicle) — Distributed cron scheduler with web UI. · area: devops-infra
- [image-js](https://github.com/image-js/image-js) — Image processing for Node and browsers; 1.0 adds TypeScript. · area: utilities
- [fast-jpeg](https://github.com/image-js/fast-jpeg) — JPEG decoder used by ImageJS. · area: utilities
- [fast-png](https://github.com/image-js/fast-png) — PNG encoder/decoder used by ImageJS. · area: utilities
- [google-spreadsheet](https://github.com/theoephraim/node-google-spreadsheet) — Google Sheets API wrapper; 5.0 released. · area: http-networking
- [minecraft-mcp-server](https://github.com/yuniko-software/minecraft-mcp-server) — MCP server for LLM-driven Minecraft bots. · area: ai-llm
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bot library under the MCP server. · area: utilities
- [Repomix](https://github.com/yamadashy/repomix) — Packs repos for LLMs; 1.4 adds commit history. · area: ai-llm
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres interface; 12.0 uses native promises only. · area: databases-orms
- [yoctocolors](https://github.com/sindresorhus/yoctocolors) — Tiny terminal colours; 2.1.2 released. · area: cli-terminal
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data generator; 10.0 is ESM-only. · area: testing
- [Sidequest](https://github.com/sidequestjs/sidequest) — Background job processor; 1.6 released. · area: messaging-queues
- [Secretlint](https://github.com/secretlint/secretlint) — Secret scanning; 11.2 released. · area: security
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; 5.15 released. · area: ai-llm
- [inversify](https://github.com/inversify/InversifyJS) — IoC container; 7.9 released. · area: utilities
- [ssh2](https://github.com/mscdex/ssh2) — SSH2 client and server in pure JS. · area: http-networking
- [pnpm](https://pnpm.io/) — Package manager; 10.15 released. · area: build-tooling
- [undici](https://github.com/nodejs/undici) — Node's HTTP client; 7.15 released. · area: http-networking
- [cminify](https://codeberg.org/Jumping-Beaver/cminify) — JavaScript minifier newly added to the benchmarks. · area: build-tooling

## Worth learning next

- Dropping `tsc`/transpile steps in a Node backend monorepo with native type stripping, and its limits (enums, namespaces, path aliases).
- Speeding up lint in CI with ESLint's multithreaded mode.
- Lambda cold start mitigation options for Node services.

## Source

- Issue on the web: https://nodeweekly.com/issues/591
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/198e755337a2cb92)
