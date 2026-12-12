---
title: "Node Weekly #532: Running other processes from Node, but better"
source: "Node Weekly"
date: 2024-05-14
topic: nodejs
tags: [node-weekly, child-processes, hot-module-replacement, graphql, server-sent-events, nodejs-releases]
link: "https://nodeweekly.com/issues/532"
gmail_thread: "18f77f6f6cec3c01"
---

## Summary

Execa 9.0 leads as a safer, cross-platform, more debuggable wrapper around `child_process`. Node 20.13.0 LTS backports performance work and makes watch mode stable, Bun 1.1.8 and Deno 1.43 bring compatibility and speed improvements, and AdonisJS gains hot module replacement via the reusable Hot Hook library. Tools include GraphQL Yoga, Better-SSE, better-sqlite3 10, Ink 5 and zx 8.1.

## Key takeaways

- Execa 9.0 focuses on security, cross-platform behaviour and debugging, adding iterable output and piping between commands.
- Node 20.13.0 LTS backports many small performance gains and stabilises watch mode; 20.13.1 fixed a Windows bug.
- Hot Hook brings hot module replacement to any Node ESM app, not just AdonisJS.
- Better-SSE is a dependency-free way to push server-sent events to browsers without WebSockets.
- better-sqlite3 10.0 keeps its synchronous API with worker thread support.
- Ink 5.0 mainly raises the minimum to Node 18.
- zx 8.1 supports both CommonJS and ESM, a wider Node range and Deno 1.x.

## Links

- [Execa 9.0 release](https://medium.com/@ehmicky/execa-9-release-d0d5daaa097f) — Announcement of Execa 9 and its features for running external commands safely. (summary from the issue)
- [Execa on GitHub](https://github.com/sindresorhus/execa) — Source repository for Execa. (summary from the issue)
- [Bash vs Execa vs zx](https://github.com/sindresorhus/execa/blob/main/docs/bash.md) — Side-by-side comparison of shell, Execa and zx syntax. (summary from the issue)
- [zx](https://github.com/google/zx) — Google's shell scripting tool, mentioned as an alternative. (summary from the issue)

### Releases and runtimes

- [Node v20.13.0 (LTS) Released](https://nodejs.org/en/blog/release/v20.13.0) — Backported performance improvements and stable watch mode. (summary from the issue)
- [Node v20.13.1](https://nodejs.org/en/blog/release/v20.13.1) — Follow-up release fixing a Windows bug. (summary from the issue)
- [Bun 1.1.8](https://bun.sh/blog/bun-v1.1.8) — More Node API support, faster `JSON.parse` and many fixes. (summary from the issue)
- [Deno 1.43](https://deno.com/blog/v1.43#nodejs-and-npm-compatibility) — Faster language server and IDE integration plus Node and npm compatibility work. (summary from the issue)
- [Deno 1.43 video](https://www.youtube.com/watch?v=1IzcI-91iQM) — Two-minute video on the release. (summary from the issue)
- [Hot Module Replacement Now in AdonisJS](https://adonisjs.com/blog/hmr-in-adonisjs) — AdonisJS apps can update without restarting. (summary from the issue)
- [AdonisJS](https://adonisjs.com/) — TypeScript-first Node framework. (summary from the issue)
- [Hot Hook](https://github.com/julien-R44/hot-hook) — The HMR library behind AdonisJS, usable in any Node ESM app. (summary from the issue)

### Articles

- [How I Made My GitHub Profile README Dynamic](https://tduyng.github.io/blog/dynamic-github-profile-readme/) — Pulling blog posts and stats into a GitHub profile README. (summary from the issue)
- [Awesome Regex](https://github.com/slevithan/awesome-regex) — Curated list of regex tools, tutorials and libraries. (summary from the issue)
- [A simple implementation to understand worker_threads in Node](https://coderoasis.com/worker-threads-nodejs/) — Builds a basic example to explain `worker_threads`. (summary from the issue)

### Code and tools

- [GraphQL Yoga](https://the-guild.dev/graphql/yoga-server) — Full-featured GraphQL server with SSE subscriptions that runs on Node, Lambda, Deno and Bun. (summary from the issue)
- [GraphQL Yoga on GitHub](https://github.com/dotansimha/graphql-yoga) — Source repository. (summary from the issue)
- [Better-SSE](https://github.com/MatthewWid/better-sse) — Dependency-free server-sent events library for Node. (summary from the issue)
- [Using server-sent events (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) — MDN guide to SSE. (summary from the issue)
- [better-sqlite3 10.0](https://github.com/WiseLibs/better-sqlite3) — Fast synchronous SQLite library, new major version. (summary from the issue)
- [better-sqlite3 API docs](https://github.com/WiseLibs/better-sqlite3/blob/master/docs/api.md) — The library's API reference. (summary from the issue)
- [Why better-sqlite3 is synchronous](https://github.com/WiseLibs/better-sqlite3#why-should-i-use-this-instead-of-node-sqlite3) — The README's case for its synchronous design. (summary from the issue)
- [Ink 5.0](https://github.com/vadimdemedes/ink) — Build interactive CLIs with React; v5 requires Node 18+. (summary from the issue)

### Releases

- [zx 8.1](https://github.com/google/zx/releases/tag/8.1.0) — Adds CommonJS and ESM support, wider Node support and Deno 1.x. (summary from the issue)
- [Tinypool 0.9](https://github.com/tinylibs/tinypool) — Minimal worker thread pool. (summary from the issue)
- [Fastify 4.27](https://github.com/fastify/fastify) — Fast, low-overhead web framework. (summary from the issue)
- [aws-lambda-fastify 4.1](https://github.com/fastify/aws-lambda-fastify) — Runs Fastify on AWS Lambda. (summary from the issue)
- [sqs-consumer 10.3](https://github.com/bbc/sqs-consumer) — BBC's SQS consumer library. (summary from the issue)
- [detect-port 1.6.1](https://github.com/node-modules/detect-port) — Finds an available port. (summary from the issue)
- [EverShop 1.1](https://github.com/evershopcommerce/evershop) — Node ecommerce platform. (summary from the issue)
- [grammY 1.23](https://github.com/grammyjs/grammY) — Telegram bot framework. (summary from the issue)
- [Pino 9.1](https://github.com/pinojs/pino/releases/tag/v9.1.0) — Fast JSON logger release. (summary from the issue)

## Packages and tools

- [execa](https://github.com/sindresorhus/execa) — Better child_process; 9.0 adds iterable output and piping. · area: cli-terminal
- [zx](https://github.com/google/zx/releases/tag/8.1.0) — Shell scripting; 8.1 adds CJS support and Deno 1.x. · area: cli-terminal
- [Node.js](https://nodejs.org/en/blog/release/v20.13.0) — Runtime; 20.13.0 LTS backports perf work and stable watch mode. · area: runtime
- [Bun](https://bun.sh/blog/bun-v1.1.8) — Runtime; 1.1.8 adds Node APIs and faster JSON.parse. · area: runtime
- [Deno](https://deno.com/blog/v1.43#nodejs-and-npm-compatibility) — Runtime; 1.43 speeds up the language server. · area: runtime
- [AdonisJS](https://adonisjs.com/blog/hmr-in-adonisjs) — Web framework; now supports HMR. · area: web-frameworks
- [hot-hook](https://github.com/julien-R44/hot-hook) — HMR for Node ESM apps. · area: build-tooling
- [graphql-yoga](https://github.com/dotansimha/graphql-yoga) — GraphQL server across runtimes. · area: web-frameworks
- [better-sse](https://github.com/MatthewWid/better-sse) — Server-sent events library. · area: http-networking
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 10.0 released. · area: databases-orms
- [ink](https://github.com/vadimdemedes/ink) — React for CLIs; 5.0 requires Node 18. · area: cli-terminal
- [tinypool](https://github.com/tinylibs/tinypool) — Worker thread pool; 0.9 released. · area: runtime
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.27 released. · area: web-frameworks
- [aws-lambda-fastify](https://github.com/fastify/aws-lambda-fastify) — Fastify on Lambda; 4.1 released. · area: devops-infra
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumers; 10.3 released. · area: messaging-queues
- [detect-port](https://github.com/node-modules/detect-port) — Free port detection; 1.6.1 released. · area: utilities
- [EverShop](https://github.com/evershopcommerce/evershop) — Ecommerce platform; 1.1 released. · area: web-frameworks
- [grammy](https://github.com/grammyjs/grammY) — Telegram bot framework; 1.23 released. · area: utilities
- [pino](https://github.com/pinojs/pino/releases/tag/v9.1.0) — JSON logger; 9.1 released. · area: observability

## Worth learning next

- Running child processes safely: argument escaping, timeouts and signal handling.
- Server-sent events versus WebSockets for one-way realtime updates.
- How ESM loader hooks make hot module replacement possible in Node.

## Source

- Issue on the web: https://nodeweekly.com/issues/532
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18f77f6f6cec3c01)
