---
title: "Node Weekly #546: Two new libraries from Sindre Sorhus"
source: "Node Weekly"
date: 2024-09-03
topic: nodejs
tags: [node-weekly, prisma, worker-threads, deno, aws-lambda, testing]
link: "https://nodeweekly.com/issues/546"
gmail_thread: "191b8b2a0ca7ab0c"
---

## Summary

Prisma 5.19 adds TypedSQL so raw SQL queries get type safety, and Node v22.8.0 adds an API for on-disk module compile caching and required coverage thresholds. Articles cover using Atomics for safe shared memory between worker threads, Ryan Dahl on Deno 2, deploying Node to Lambda with OpenTofu and GitHub Actions, VS Code's internals, why Playwright is less flaky than Selenium, a 3.78MB Docker image and Sentry's mutation testing. Sindre Sorhus released yocto-spinner and multicast-stream, alongside google-spreadsheet, Light My Request and many releases.

## Key takeaways

- Prisma 5.19's TypedSQL lets you write raw SQL files and get typed results in TypeScript.
- Node 22.8.0 adds a programmatic API for the module compile cache (alternative to `NODE_COMPILE_CACHE`) and lets the test runner enforce coverage thresholds.
- `Atomics` on a `SharedArrayBuffer` avoids race conditions when worker threads share memory.
- Playwright's speed pushes you to write UI tests that wait correctly, which makes them less flaky than Selenium tests.
- Fastify's light-my-request injects fake HTTP requests into a server without a socket, handy for tests.
- Mutation testing (as Sentry does on its JS SDKs) checks whether tests actually catch changed behaviour.

## Links

- [Prisma 5.19.0, Now with 'Typed SQL'](https://www.prisma.io/blog/announcing-typedsql-make-your-raw-sql-queries-type-safe-with-prisma-orm) — Prisma's new version lets you write raw SQL with type-safe results. (summary from the issue)
- [Is Prisma an ORM?](https://www.prisma.io/docs/orm/overview/prisma-in-your-stack/is-prisma-an-orm) — Prisma docs on how its declarative approach compares to traditional ORMs. (summary from the issue)
- [What is Prisma?](https://www.prisma.io/docs/orm/overview/introduction/what-is-prisma) — Introduction to Prisma ORM. (summary from the issue)
- [Node v22.8.0 (Current) Released](https://nodejs.org/en/blog/release/v22.8.0) — Minor release adding an on-disk module compile cache API and required code coverage thresholds. (summary from the issue)
- [Multithreaded Programming in Node.js using Atomics](https://pavel-romanov.com/multithreading-in-nodejs-using-atomics-for-safe-shared-memory-operations) — Pavel Romanov shows how Atomics make shared memory between worker threads safer. (summary from the issue)
- [Node.js worker threads docs](https://nodejs.org/api/worker_threads.html) — Reference for Node's worker threads. (summary from the issue)
- [Talking Deno 2 with Ryan Dahl](https://www.youtube.com/watch?v=tZBCq8Ijkgw) — Syntax.fm talks with Ryan Dahl about Deno 2's features, Next.js support and Deno's focus on simplicity and security. (summary from the issue)
- [How to Deploy Node to AWS Lambda with OpenTofu and GitHub Actions](https://developer-friendly.blog/blog/2024/09/02/how-to-deploy-nodejs-to-aws-lambda-with-opentofu--github-actions/) — A heavily tooled Lambda deployment pipeline using OpenTofu and GitHub Actions. (summary from the issue)
- [Behind the Scenes: The Making of VS Code](https://www.youtube.com/watch?v=BDU63r4bS9Q) — Principal engineers on the Electron-based editor discuss how it's built. (summary from the issue)
- [Why Playwright is Less Flaky Than Selenium](https://justin.searls.co/links/2024-08-29-why-playwright-is-less-flaky-than-selenium/) — Justin Searls argues Playwright's speed forces correct UI tests from day one. (summary from the issue)
- [How I Created a 3.78MB Docker Image for a JavaScript Service](https://shenzilong.cn/record/How%20I%20Created%20a%203.78MB%20Docker%20Image%20for%20a%20JavaScript%20Service) — An unconventional approach to shrinking a JavaScript service's Docker image. (summary from the issue)
- [How Sentry Uses Mutation Testing on its JavaScript SDKs](https://sentry.engineering/blog/js-mutation-testing-our-sdks) — Sentry on applying mutation testing to its SDKs. (summary from the issue)
- [How to Handle Errors in Next.js for Node with the App Router](https://blog.appsignal.com/2024/08/28/how-to-handle-errors-in-nextjs-for-node-with-the-app-router.html) — Error handling patterns for Next.js App Router apps. (summary from the issue)
- [Is Wasp the JavaScript Answer to Django for Web Development?](https://wasp-lang.dev/blog/2024/08/20/django-vs-wasp) — Wasp compares its full-stack framework with Django. (summary from the issue)

### Code and tools

- [yocto-spinner](https://github.com/sindresorhus/yocto-spinner) — Sindre Sorhus's tiny, minimal terminal spinner. (summary from the issue)
- [google-spreadsheet](https://theoephraim.github.io/node-google-spreadsheet/) — Work with Google Sheets from Node at cell, row, worksheet or document level, with several auth options. (summary from the issue)
- [google-spreadsheet GitHub repo](https://github.com/theoephraim/node-google-spreadsheet) — Source for the wrapper. (summary from the issue)
- [Light My Request](https://github.com/fastify/light-my-request) — Injects fake HTTP requests into a Node server without a socket, for tests and debugging. (summary from the issue)
- [multicast-stream](https://github.com/sindresorhus/multicast-stream) — A stream several consumers can read independently. (summary from the issue)
- [Path-to-RegExp 8.0](https://github.com/pillarjs/path-to-regexp/releases/tag/v8.0.0) — Converts path strings into regular expressions. (summary from the issue)
- [Mongoose 8.6](https://mongoosejs.com/) — MongoDB object modeling library. (summary from the issue)
- [LogTape 0.5](https://logtape.org/) — Zero-dependency logger for Deno, Node, Bun and browsers. (summary from the issue)
- [Wasp 0.14.1](https://github.com/wasp-lang/wasp) — A Rails-like framework built on Node, React and Prisma. (summary from the issue)
- [Discord.js 14.16](https://github.com/discordjs/discord.js) — Library for Discord's API. (summary from the issue)
- [NVM Desktop 3.4](https://github.com/1111mp/nvm-desktop) — A desktop UI for managing Node versions. (summary from the issue)
- [zx 8.1.5](https://github.com/google/zx/releases/tag/8.1.5) — Google's shell scripting tool for Node. (summary from the issue)
- [hyperid 3.3](https://github.com/mcollina/hyperid) — Fast unique ID generation. (summary from the issue)
- [Pino 9.4](https://github.com/pinojs/pino/releases/tag/v9.4.0) — Fast JSON logger. (summary from the issue)

## Packages and tools

- [prisma](https://www.prisma.io/blog/announcing-typedsql-make-your-raw-sql-queries-type-safe-with-prisma-orm) — ORM; 5.19 adds TypedSQL. · area: databases-orms
- [Node.js](https://nodejs.org/en/blog/release/v22.8.0) — Runtime; 22.8.0 adds a compile cache API and coverage thresholds. · area: runtime
- [OpenTofu](https://developer-friendly.blog/blog/2024/09/02/how-to-deploy-nodejs-to-aws-lambda-with-opentofu--github-actions/) — Infrastructure as code tool used to deploy Lambda. · area: devops-infra
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing tool. · area: testing
- [yocto-spinner](https://github.com/sindresorhus/yocto-spinner) — Tiny terminal spinner. · area: cli-terminal
- [google-spreadsheet](https://github.com/theoephraim/node-google-spreadsheet) — Google Sheets API wrapper. · area: utilities
- [light-my-request](https://github.com/fastify/light-my-request) — Fake HTTP injection for tests. · area: testing
- [multicast-stream](https://github.com/sindresorhus/multicast-stream) — Multi-consumer stream. · area: utilities
- [path-to-regexp](https://github.com/pillarjs/path-to-regexp/releases/tag/v8.0.0) — Path to regex; 8.0 released. · area: http-networking
- [mongoose](https://mongoosejs.com/) — MongoDB ODM; 8.6 released. · area: databases-orms
- [@logtape/logtape](https://logtape.org/) — Cross-runtime logger; 0.5 released. · area: observability
- [wasp](https://github.com/wasp-lang/wasp) — Full-stack framework; 0.14.1 released. · area: web-frameworks
- [discord.js](https://github.com/discordjs/discord.js) — Discord API library; 14.16 released. · area: utilities
- [nvm-desktop](https://github.com/1111mp/nvm-desktop) — Desktop UI for Node versions; 3.4 released. · area: devops-infra
- [nvm](https://github.com/nvm-sh/nvm) — Node Version Manager. · area: devops-infra
- [zx](https://github.com/google/zx/releases/tag/8.1.5) — Shell scripting; 8.1.5 released. · area: cli-terminal
- [hyperid](https://github.com/mcollina/hyperid) — Unique ID generator; 3.3 released. · area: utilities
- [pino](https://github.com/pinojs/pino/releases/tag/v9.4.0) — JSON logger; 9.4 released. · area: observability

## Worth learning next

- Sharing memory between worker threads with SharedArrayBuffer and Atomics.
- Type-safe raw SQL options in Node: Prisma TypedSQL, Kysely and pgTyped.
- Mutation testing a Node codebase with Stryker.

## Source

- Issue on the web: https://nodeweekly.com/issues/546
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/191b8b2a0ca7ab0c)
