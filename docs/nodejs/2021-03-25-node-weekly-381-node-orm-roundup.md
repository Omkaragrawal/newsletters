---
title: "Node Weekly #381: A Node ORM roundup"
source: "Node Weekly"
date: 2021-03-25
topic: nodejs
tags: [node-weekly, worker-threads, orm, nodejs-releases, cloudflare-workers]
link: "https://nodeweekly.com/issues/381"
gmail_thread: "17869df02c056121"
---

## Summary

Piscina offers a fast worker thread pool that limits and cancels Node workers, and SitePoint compares nine JavaScript and TypeScript ORMs with code samples. Node 15.12.0 speeds up promise-based file reads and writes, marks N-API v8 stable and switches to a QUIC-capable OpenSSL fork, while Worktop brings an Express-like framework to Cloudflare Workers; tutorials range from Makefiles versus npm scripts to Redis queues.

## Key takeaways

- Piscina pools worker threads, caps concurrency and supports cancelling tasks, which suits CPU-heavy work off the main thread.
- The ORM roundup covers nine options, including Knex.js, Mongoose and TypeORM, with code for each.
- Node 15.12.0 makes `fs/promises` reads and writes faster, marks N-API v8 stable and moves to an OpenSSL fork with QUIC support.
- Worktop is a router and framework in the style of Express or Fastify for Cloudflare Workers.
- When npm scripts grow large, some teams prefer Makefiles for dependencies between tasks.
- pkg 4.5 packages a Node project into a single executable.

## Links

- [Piscina: A Fast Worker Thread Pool Implementation](https://github.com/piscinajs/piscina) — A pool that controls how many worker threads run and can cancel them (summary from the issue)
- [A Look at Nine JavaScript and TypeScript ORMs](https://www.sitepoint.com/javascript-typescript-orms/) — A detailed roundup with code examples of nine ORMs, including Knex.js, Mongoose and TypeORM (summary from the issue)
- [Node v15.12.0 (Current) Released](https://nodejs.org/en/blog/release/v15.12.0/) — Release notes: faster promise-based file reads and writes, N-API v8 stable, and a QUIC-capable OpenSSL fork (summary from the issue)
- [PR: N-API v8 stable](https://github.com/nodejs/node/pull/37652) — The change marking N-API version 8 as stable (summary from the issue)
- [PR: switch to QUIC-enabled OpenSSL fork](https://github.com/nodejs/node/pull/37601) — The change moving Node's bundled OpenSSL to a fork with QUIC support (summary from the issue)
- [Worktop: A 'Next Generation' Web Framework for Cloudflare Workers](https://github.com/lukeed/worktop) — An Express- or Fastify-like framework built for Cloudflare Workers (summary from the issue)

### Tutorials and stories

- [Why I Prefer Makefiles Over `package.json` Scripts](https://spin.atomicobject.com/2021/03/22/makefiles-vs-package-json-scripts/) — John Ruble argues for Makefiles once npm scripts grow large (summary from the issue)
- [Non-Blocking I/O and How Node Uses It (in Friendly Terms)](https://www.youtube.com/watch?v=wB9tIg209-8) — An 8-minute animated explainer of Node's non-blocking I/O (summary from the issue)
- [I Finally Escaped Node (and You Can Too)](https://acco.io/i-escaped-node) — Anthony Accomazzo's opinion piece on frustrations with Node's inconsistent design (summary from the issue)
- [What's New in Socket.io 4?](https://ably.com/blog/whats-new-in-socketio-4) — A practical look at the changes in Socket.io 4 for real-time apps (summary from the issue)
- [Socket.IO 4 release post](https://socket.io/blog/socket-io-4-release/) — The official announcement of Socket.IO 4 (summary from the issue)
- [How to Interactively Debug Node Apps with the Built-in and VS Code Debuggers](https://docs.microsoft.com/en-us/learn/modules/debug-nodejs/) — A Microsoft Learn module on debugging Node apps with the built-in and VS Code debuggers (summary from the issue)
- [How to Work with Queues using Redis and Node.js](https://www.youtube.com/watch?v=b7DJEAJZsG0) — A video tutorial on Redis-backed job queues in Node (summary from the issue)
- [Handling User Permissions in JavaScript](https://css-tricks.com/handling-user-permissions-in-javascript/) — An approach to modelling and checking user permissions in JavaScript (summary from the issue)

### Code and tools

- [wordwrapjs: A Word Wrapping Library for Node and Browser](https://github.com/75lb/wordwrapjs) — A word-wrapping library with over 700,000 weekly downloads (summary from the issue)
- [Rosie 2.1: A Factory for Building JavaScript Objects](https://github.com/rosiejs/rosie) — Generates test objects from factory definitions; first update in years (summary from the issue)
- [pkg 4.5.0: Package Your Node Project Into an Executable](https://github.com/vercel/pkg) — Bundles a Node project into a single executable, with a recent cleanup (summary from the issue)
- [jsonld.js: A JSON-LD Processor and API Implementation](https://github.com/digitalbazaar/jsonld.js) — A JSON-LD processor and API for JavaScript (summary from the issue)
- [Commander 7.2: Node Command-Line Interfaces Made Easy](https://github.com/tj/commander.js) — Long-standing library for building command-line apps in Node (summary from the issue)
- [node-dev 6.6: Zero-Conf Node Process Restarting](https://github.com/fgnass/node-dev) — Restarts a process only when required files change; 6.6 extends `--clear` (summary from the issue)
- [TypeScript Dedent: Smartly Trim and Strip Indentation from Multiline Strings](https://github.com/tamino-martinius/node-ts-dedent) — Cleans up indentation in multiline template strings (summary from the issue)
- [query-string 7.0: Parse and Stringify URL Query Strings](https://github.com/sindresorhus/query-string) — Parses and builds URL query strings (summary from the issue)

## Packages and tools

- [piscina](https://github.com/piscinajs/piscina) — Fast worker thread pool with cancellation. · area: runtime
- [knex](https://www.npmjs.com/package/knex) — SQL query builder covered in the ORM roundup. · area: databases-orms
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM covered in the ORM roundup. · area: databases-orms
- [typeorm](https://www.npmjs.com/package/typeorm) — TypeScript ORM covered in the roundup. · area: databases-orms
- [Node.js](https://nodejs.org/) — Runtime; 15.12.0 with faster fs/promises, N-API v8 stable and QUIC-capable OpenSSL. · area: runtime
- [worktop](https://github.com/lukeed/worktop) — Web framework for Cloudflare Workers. · area: web-frameworks
- [socket.io](https://socket.io/blog/socket-io-4-release/) — Real-time communication; version 4. · area: http-networking
- [wordwrapjs](https://github.com/75lb/wordwrapjs) — Word wrapping for Node and browser. · area: utilities
- [rosie](https://github.com/rosiejs/rosie) — Factory for building test objects; 2.1 released. · area: testing
- [pkg](https://github.com/vercel/pkg) — Package a Node project into an executable; 4.5.0 released. · area: build-tooling
- [jsonld](https://github.com/digitalbazaar/jsonld.js) — JSON-LD processor. · area: utilities
- [commander](https://github.com/tj/commander.js) — CLI framework; 7.2 released. · area: cli-terminal
- [node-dev](https://github.com/fgnass/node-dev) — Restart Node on file changes; 6.6 extends --clear. · area: cli-terminal
- [ts-dedent](https://github.com/tamino-martinius/node-ts-dedent) — Strip indentation from multiline strings. · area: utilities
- [query-string](https://github.com/sindresorhus/query-string) — Parse and stringify query strings; 7.0 released. · area: http-networking

## Worth learning next

- Offload CPU-bound work in a Node API to a Piscina pool and measure event loop delay before and after.
- Choosing between a query builder (Knex) and a full ORM (TypeORM, Prisma) for a Postgres-backed service.
- Running JavaScript at the edge with Cloudflare Workers and how it differs from Node.

## Source

- Issue on the web: https://nodeweekly.com/issues/381
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17869df02c056121)
