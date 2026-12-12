---
title: "Node Weekly #560: A look back at Node's 2024"
source: "Node Weekly"
date: 2024-12-17
topic: nodejs
tags: [node-weekly, year-in-review, nodejs-releases, performance, streams, esm]
link: "https://nodeweekly.com/issues/560"
gmail_thread: "193d4c4f298fe71f"
---

## Summary

The final issue of 2024 looks back at Node's year: v22 and its move to LTS, v23, a new mascot, Express 5.0, TypeScript type stripping and the native SQLite module, plus the year's most-clicked items, led by Matteo Collina's guide to streams. Node v23.4.0 adds tracing for environment variable access and `assert.partialDeepStrictEqual`, and NodeSource benchmarks show substantial performance gains from Node 18 through 22. The newsletter then takes a two-week break, returning on January 7, 2025.

## Key takeaways

- Node's 2024 highlights were v22 to LTS, v23, Express 5.0, native TypeScript type stripping and `node:sqlite`.
- Node 23.4.0 adds `assert.partialDeepStrictEqual` for checking that only some properties match, and tracing of environment variable use.
- NodeSource's benchmarks show meaningful performance improvements from Node 18 and 20 to 22.
- The most-read item of the year was a guide to reading and writing streams.
- Platformatic's Nine Node Pillars give a checklist for running Node in large enterprise apps.
- TypeSpec defines APIs in a TypeScript-like language and generates OpenAPI specs, clients, servers and docs.

## Links

### 2024 roundup

- [Node.js 22 release announcement](https://nodejs.org/en/blog/announcements/v22-release-announce) — The v22 release from earlier in the year. (summary from the issue)
- [Node v22.11.0 (LTS)](https://nodejs.org/en/blog/release/v22.11.0) — The release where v22 became LTS. (summary from the issue)
- [Node v23.0.0](https://nodejs.org/en/blog/release/v23.0.0) — The v23 release. (summary from the issue)
- [Express 5.0 release](https://expressjs.com/2024/10/15/v5-release.html) — Express 5.0, finally released in 2024. (summary from the issue)
- [Running TypeScript natively](https://nodejs.org/en/learn/typescript/run-natively) — Node's guide to type stripping. (summary from the issue)
- [node:sqlite docs](https://nodejs.org/api/sqlite.html) — The native SQLite module still in development. (summary from the issue)

### This week

- [Node v23.4.0 (Current) Released](https://nodejs.org/en/blog/release/v23.4.0) — Adds tracing for environment variable use and `assert.partialDeepStrictEqual`. (summary from the issue)
- [The State of Node.js Performance in 2024](https://nodesource.com/blog/State-of-Nodejs-Performance-2024) — NodeSource benchmarks showing the gains from Node 18 and 20 through 22. (summary from the issue)
- [Benchmarking GraphQL Solutions in the JS/TS Landscape](https://tomekdev.com/posts/benchmarking-graphql-solutions-in-the-js-ts-landscape) — Benchmarks comparing JavaScript and TypeScript GraphQL servers. (summary from the issue)
- [Exploring the Core Concepts of Node.js Readable Streams](https://pavel-romanov.com/exploring-the-core-concepts-of-nodejs-readable-streams) — The key ideas behind readable streams. (summary from the issue)
- [Parallel Computing in Node.js via HPX Addons](https://blog.brakmic.com/parallel-computing-in-node-js-via-hpx-addons/) — Parallel computing in Node with HPX-based native addons. (summary from the issue)
- [A Deep Dive into CommonJS and ES Modules in Node](https://blog.appsignal.com/2024/12/11/a-deep-dive-into-commonjs-and-es-modules-in-nodejs.html) — How the two module systems work and interoperate. (summary from the issue)

### Quick releases

- [Fastify 5.2](https://github.com/fastify/fastify) — Fast, low-overhead web framework. (summary from the issue)
- [express-rate-limit 7.5](https://github.com/express-rate-limit/express-rate-limit) — Basic rate limiting middleware for Express. (summary from the issue)
- [pnpm 10.0 Release Candidate](https://github.com/pnpm/pnpm/releases/tag/v10.0.0-rc.0) — The first RC of the next pnpm major. (summary from the issue)
- [ESLint v9.17.0](https://eslint.org/blog/2024/12/eslint-v9.17.0-released/) — ESLint release announcement. (summary from the issue)

### Top Node items of 2024

- [A Guide to Reading and Writing Node.js Streams](https://blog.platformatic.dev/a-guide-to-reading-and-writing-nodejs-streams) — The year's most-clicked item, on stream benefits, use cases and common misunderstandings. (summary from the issue)
- [Node streams documentation](https://nodejs.org/api/stream.html) — The official stream API docs. (summary from the issue)
- [The Nine Node Pillars](https://www.platformatichq.com/node-principles) — A checklist of practices for running Node in enterprise environments. (summary from the issue)
- [10 Modern Node.js Runtime Features to Start Using in 2024](https://snyk.io/blog/10-modern-node-js-runtime-features/) — Recent built-in features developers may not be using yet. (summary from the issue)
- [Introducing Express v5](https://expressjs.com/2024/10/15/v5-release.html) — The plan for Express 5, with security and process work still to come. (summary from the issue)
- [Express security audit milestone](https://expressjs.com/2024/10/22/security-audit-milestone-achievement.html) — Express's follow-up on its security audit. (summary from the issue)
- [TypeSpec](https://typespec.io/) — Microsoft's language for describing APIs and generating OpenAPI specs, clients, servers and docs. (summary from the issue)
- [TypeSpec 0.63 release notes](https://typespec.io/docs/release-notes/release-2024-12-10/) — The latest TypeSpec release. (summary from the issue)
- [Bringing Types to APIs with TypeSpec](https://zuplo.com/blog/2023/04/19/bringing-types-to-apis-with-typespec) — How TypeSpec works in practice. (summary from the issue)
- [zx v8.0](https://github.com/google/zx/releases/tag/8.0.0) — Google's toolkit for shell scripting with Node; v8 was much smaller and faster. (summary from the issue)
- [zx v8.2.4](https://github.com/google/zx/releases/tag/8.2.4) — The latest zx release. (summary from the issue)
- [The Node.js Best Practices List: 2024 Edition](https://github.com/goldbergyoni/nodebestpractices#readme) — A regularly updated guide covering error handling, code style, Docker and security. (summary from the issue)
- [Announcing AdonisJS v6](https://adonisjs.com/blog/adonisjs-v6-announcement) — The TypeScript-first, ESM-by-default backend framework's current major. (summary from the issue)
- [AdonisJS docs](https://docs.adonisjs.com/guides/introduction) — The AdonisJS guides. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v23.4.0) — Runtime; 23.4.0 adds assert.partialDeepStrictEqual. · area: runtime
- [express](https://expressjs.com/2024/10/15/v5-release.html) — Web framework; 5.0 released in 2024. · area: web-frameworks
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.2 released. · area: web-frameworks
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting for Express; 7.5 released. · area: security
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v10.0.0-rc.0) — Package manager; 10.0 RC. · area: build-tooling
- [ESLint](https://eslint.org/blog/2024/12/eslint-v9.17.0-released/) — Linter; 9.17.0 released. · area: build-tooling
- [TypeSpec](https://typespec.io/) — API definition language and generators. · area: build-tooling
- [zx](https://github.com/google/zx/releases/tag/8.2.4) — Shell scripting with Node; 8.2.4 is latest. · area: cli-terminal
- [AdonisJS](https://adonisjs.com/blog/adonisjs-v6-announcement) — TypeScript-first backend framework; v6. · area: web-frameworks

## Worth learning next

- Node streams in depth: backpressure, pipeline() and async iteration.
- Designing APIs with TypeSpec and generating OpenAPI from it.
- Reading NodeSource's benchmarks to decide when to upgrade production from Node 20 to 22.

## Source

- Issue on the web: https://nodeweekly.com/issues/560
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/193d4c4f298fe71f)
