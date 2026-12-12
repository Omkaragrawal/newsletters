---
title: "Node Weekly #576: Koa 3.0, Node 22.15.0, and a V8 boost"
source: "Node Weekly"
date: 2025-04-29
topic: nodejs
tags: [node-weekly, koa, nodejs-releases, v8, ci-security, bun]
link: "https://nodeweekly.com/issues/576"
gmail_thread: "19682a8600a47556"
---

## Summary

Koa 3.0 arrives as a modern, Express-related middleware framework just as Express itself regains momentum. Node 22.15.0 LTS brings 300+ commits including system certificate support on Windows and macOS and `process.execve`, while Node 18 reaches end of life and Node 23 enters maintenance ahead of Node 24. The TSC also explains the March CI security incident, and V8 introduces explicit compile hints for faster startup.

## Key takeaways

- Koa 3.0 is out; see its release notes for breaking changes if you're on Koa 2.
- Node 22.15.0 LTS adds use of system certificates on Windows and macOS and `process.execve`.
- Node 18 reached end of life on April 30, 2025, and Node 23 gets no more planned releases; upgrade to 22 (or 24 when it lands).
- The Node CI incident came from a flaw in a Jenkins pipeline that attackers exploited; the post explains the fix.
- V8 explicit compile hints (Chrome 136) let you mark files for eager compilation to speed up startup.
- Vercel's Node functions can now detect cancelled requests and stop work early.

## Links

### Featured

- [Koa 3.0](https://koajs.com/) — The Express-related middleware framework hits 3.0 as a modern alternative (summary from the issue)
- [Express v5.1 announcement](https://expressjs.com/2025/03/31/v5-1-latest-release.html) — Context on Express's recent revival (summary from the issue)
- [Koa v3.0.0 release notes](https://github.com/koajs/koa/releases/tag/v3.0.0) — Changes in Koa 3 (summary from the issue)
- [Node v22.15.0 (LTS) Released](https://nodejs.org/en/blog/release/v22.15.0) — 300+ commits including system certs on Windows and macOS and `process.execve` (summary from the issue)
- [PR: process.execve](https://github.com/nodejs/node/pull/56496) — The PR that added execve (summary from the issue)

### In brief

- [Node.js previous releases](https://nodejs.org/en/about/previous-releases) — Release line schedule; v18 reaches EOL (summary from the issue)
- [Bun passes Node's events tests](https://x.com/bunjavascript/status/1915633844155527208) — Bun now passes 100% of Node's `events` module tests (summary from the issue)
- [Bun llms-full.txt](https://bun.sh/llms-full.txt) — Plain-text Bun docs for feeding to LLMs (summary from the issue)
- [Vercel Node functions support request cancellation](https://vercel.com/changelog/node-js-vercel-functions-now-support-request-cancellation) — Functions can detect cancelled requests and halt (summary from the issue)
- [The Node.js Test CI Security Incident Explained](https://nodejs.org/en/blog/vulnerability/march-2025-ci-incident) — The TSC details the Jenkins pipeline exploit and its resolution (summary from the issue)
- [Giving V8 a Heads-Up: Explicit Compile Hints](https://v8.dev/blog/explicit-compile-hints) — Marja Hölttä on directing eager compilation for faster startup (summary from the issue)

### Articles

- [How our npm Packages Hit 1 Billion Downloads](https://forwardemail.net/en/blog/docs/how-npm-packages-billion-downloads-shaped-javascript-ecosystem) — Forward Email's story behind its widely used packages (summary from the issue)
- [Making a Static Site Generator Even Smaller using async-tree](https://jan.miksovsky.com/posts/2025/04-23-async-tree.html) — Jan Miksovsky shrinks an SSG with the async-tree approach (summary from the issue)
- [How To Write Unit Tests in Node with Mocha](https://blog.appsignal.com/2025/04/23/how-to-write-unit-tests-in-nodejs-using-mocha.html) — Antonello Zanini's Mocha guide (summary from the issue)

### Code and tools

- [Seyfert](https://www.seyfert.dev/) — Framework for Discord bots, now also on Deno and Bun (summary from the issue)
- [Seyfert first command guide](https://www.seyfert.dev/guide/getting-started/first-command) — Getting started with a bot command (summary from the issue)
- [Seyfert GitHub repo](https://github.com/tiramisulabs/seyfert) — Source for Seyfert (summary from the issue)
- [Announcing Scala.js 1.19.0](https://www.scala-js.org/news/2025/04/21/announcing-scalajs-1.19.0/) — Release of the Scala-to-JavaScript compiler (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — 4.96 supports gpt-image-1 (summary from the issue)
- [Image generation API announcement](https://openai.com/index/image-generation-api/) — OpenAI's post on gpt-image-1 (summary from the issue)
- [NestJS](https://github.com/nestjs/nest) — Enterprise Node framework; 11.1 (summary from the issue)
- [Electron 36.0 release](https://github.com/electron/electron/releases/tag/v36.0.0) — Desktop app framework release (summary from the issue)
- [Mongoose 8.14 release](https://github.com/Automattic/mongoose/releases/tag/8.14.0) — MongoDB ODM release (summary from the issue)
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 20.5 (summary from the issue)
- [node-argon2](https://github.com/ranisalt/node-argon2) — Argon2 password hashing bindings; 0.43 (summary from the issue)
- [Middy](https://github.com/middyjs/middy) — Lambda middleware engine; 6.2 (summary from the issue)
- [Jasmine 5.7 release notes](https://github.com/jasmine/jasmine/blob/main/release_notes/5.7.0.md) — Testing framework release (summary from the issue)
- [Chartbrew](https://github.com/chartbrew/chartbrew) — Live reporting dashboards; 4.0 (summary from the issue)
- [pnpm 10.10 release](https://github.com/pnpm/pnpm/releases/tag/v10.10.0) — Package manager release (summary from the issue)

### Elsewhere in JavaScript

- [TypeScript is Like C#](https://typescript-is-like-csharp.chrlschn.dev/) — Side-by-side TypeScript and C# examples (summary from the issue)
- [DuckDB-WASM Doom experiment](https://www.hey.earth/posts/duckdb-doom) — A basic 3D game built on DuckDB-WASM (summary from the issue)
- [p5.js 2.0](https://medium.com/processing-foundation/p5-js-2-0-you-are-here-f827f40519a7) — Major release of the creative coding library (summary from the issue)
- [Deno v2.3 is almost here](https://deno.news/archive/deno-v23-is-almost-here) — Recent Deno improvements ahead of 2.3 (summary from the issue)
- [Give it away for free](https://simonwillison.net/2025/Apr/28/give-it-away-for-free/) — Simon Willison argues static HTML and JS is best for free tools (summary from the issue)
- [Add JSR packages with pnpm and Yarn](https://deno.com/blog/add-jsr-with-pnpm-yarn) — Using JSR packages from pnpm and Yarn (summary from the issue)

## Packages and tools

- [koa](https://koajs.com/) — Middleware framework; 3.0. · area: web-frameworks
- [express](https://expressjs.com/) — Web framework; 5.1 is latest. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 22.15.0 LTS adds system certs and process.execve. · area: runtime
- [Bun](https://bun.sh/) — Runtime passing Node's events tests. · area: runtime
- [V8](https://v8.dev/) — Engine adding explicit compile hints. · area: runtime
- [mocha](https://www.npmjs.com/package/mocha) — Test framework. · area: testing
- [seyfert](https://github.com/tiramisulabs/seyfert) — Discord bot framework. · area: utilities
- [Scala.js](https://www.scala-js.org/) — Scala-to-JavaScript compiler; 1.19. · area: build-tooling
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.96. · area: ai-llm
- [@nestjs/core](https://github.com/nestjs/nest) — NestJS; 11.1. · area: web-frameworks
- [electron](https://github.com/electron/electron) — Desktop framework; 36.0. · area: frontend-ui
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.14. · area: databases-orms
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 20.5. · area: utilities
- [argon2](https://github.com/ranisalt/node-argon2) — Argon2 hashing; 0.43. · area: security
- [middy](https://github.com/middyjs/middy) — Lambda middleware; 6.2. · area: devops-infra
- [jasmine](https://github.com/jasmine/jasmine) — Test framework; 5.7. · area: testing
- [chartbrew](https://github.com/chartbrew/chartbrew) — Reporting dashboards; 4.0. · area: frontend-ui
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.10. · area: build-tooling
- [p5](https://www.npmjs.com/package/p5) — Creative coding library; 2.0. · area: frontend-ui
- [DuckDB-WASM](https://www.hey.earth/posts/duckdb-doom) — DuckDB compiled to WebAssembly. · area: databases-orms

## Worth learning next

- Compare Koa 3's async middleware model with Express 5 for new services.
- Lessons from the Node CI incident for securing your own Jenkins or Actions pipelines.
- Using the OS certificate store from Node in corporate networks.

## Source

- Issue on the web: https://nodeweekly.com/issues/576
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19682a8600a47556)
