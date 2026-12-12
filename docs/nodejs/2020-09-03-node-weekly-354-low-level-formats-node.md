---
title: "Node Weekly #354: The art of working with low level formats in Node"
source: "Node Weekly"
date: 2020-09-03
topic: nodejs
tags: [node-weekly, binary-formats, data-processing, cli-tools, package-managers]
link: "https://nodeweekly.com/issues/354"
gmail_thread: "17454c3f0136b5f0"
---

## Summary

A Low Level JavaScript video walks through parsing and creating WAV files, and TensorFlow introduces Danfo.js, a Pandas-like data library for JavaScript. Commander 6.1, Yarn 2.2 with a new dedupe command and Node 14.9.0 are the releases. Tutorials cover serverless GraphQL on AWS, Mongoose optimistic concurrency and an argument against pasting data into online tools like jwt.io, and tools include np, Grant and file-type.

## Key takeaways

- Danfo.js brings DataFrame-style data processing to JavaScript.
- Yarn 2.2 is smaller and faster and adds `yarn dedupe` for merging overlapping dependency ranges.
- Node 14.9.0 upgrades libuv and npm 6.14.8.
- Mongoose 5.10 adds optimistic concurrency for safer concurrent document updates.
- Don't paste tokens or sensitive JSON into online tools; use local equivalents even for non-production data.
- np wraps `npm publish` with checks, tests and tag pushing.

## Links

- [Making WAVs: Understanding, Parsing, and Creating Wave Files](https://www.youtube.com/watch?v=udbA7u1zYfc) — Low Level JavaScript video on the WAV format and how to read and write it. (summary from the issue)
- [Danfo.js: A Pandas-Like Library for Data Processing](https://blog.tensorflow.org/2020/08/introducing-danfo-js-pandas-like-library-in-javascript.html) — TensorFlow blog introduces Danfo.js and its Pandas-style data structures. (summary from the issue)
- [Commander 6.1](https://github.com/tj/commander.js) — Full-featured library for Node CLIs with options, subcommands and help. (summary from the issue)
- [Yarn 2.2 Package Manager Released](https://dev.to/arcanis/yarn-2-2-dedupe-faster-lighter-ha5) — Yarn 2.2 is lighter and faster and adds a dedupe command. (summary from the issue)
- [Node v14.9.0 (Current) Released](https://nodejs.org/en/blog/release/v14.9.0/) — Minor release upgrading libuv and npm. (summary from the issue)

### Tutorials

- [How to Build a Low-Latency Serverless GraphQL API on AWS with Node, AppSync, Lambda, and DynamoDB](https://www.youtube.com/watch?v=_9DFFg-pNss) — Nader Dabit's 28-minute video combining AppSync, Lambda and DynamoDB. (summary from the issue)
- [Adding an Auto-Generated Admin Panel to Koa Apps](https://medium.com/@tadeuszkora/koa-just-got-a-beautiful-auto-generated-admin-panel-f5f89d83e892) — AdminBro now supports Koa. (summary from the issue)
- [What's New in Mongoose 5.10: Optimistic Concurrency](http://thecodebarbarian.com/whats-new-in-mongoose-5-10-optimistic-concurrency.html) — Valeri Karpov explains the new optimistic concurrency option. (summary from the issue)
- [How To Build a Twitch Chat Bot with Node](https://www.youtube.com/watch?v=9SO3-IKQTqc) — James Q Quick builds a Twitch chat bot. (summary from the issue)
- [The Expressway to Fastify with Matteo Collina](https://realtalkjavascript.simplecast.com/episodes/episode-96-expressway-to-fastify-with-matteo-collina) — Podcast on Fastify's performance focus and why choose it over Express. (summary from the issue)
- [Why I Actively Discourage Online Tooling like jwt.io and Online JSON Validators](https://www.jvt.me/posts/2020/09/01/against-online-tooling/) — Jamie Tanna argues for local tools when handling any sensitive data. (summary from the issue)

### Tools, Resources and Libraries

- [np](https://github.com/sindresorhus/np) — Interactive `npm publish` that checks contents, runs tests and pushes commits and tags. (summary from the issue)
- [Caterpillar 6.4](https://github.com/bevry/caterpillar) — Logger with RFC log levels, filtering, transforms and piping to several outputs. (summary from the issue)
- [Grant 5.4](https://github.com/simov/grant) — OAuth proxy for Express, Koa, Hapi and Fastify with 200+ providers, also usable serverless. (summary from the issue)
- [Mongoose Execution Time](https://github.com/sabljakovich/mongoose-execution-time) — Plugin that measures and logs query execution time. (summary from the issue)
- [file-type](https://github.com/sindresorhus/file-type) — Detects a file's type from its bytes in Node and browsers. (summary from the issue)
- [EVT](https://github.com/garronej/evt) — Type-safe EventEmitter replacement for TypeScript and Deno. (summary from the issue)

## Packages and tools

- [danfojs](https://github.com/opensource9ja/danfojs) — Pandas-like data processing for JavaScript. · area: utilities
- [commander](https://github.com/tj/commander.js) — CLI framework; 6.1 released. · area: cli-terminal
- [yarn](https://dev.to/arcanis/yarn-2-2-dedupe-faster-lighter-ha5) — Package manager; 2.2 adds dedupe and is lighter. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 14.9.0 upgrades libuv and npm. · area: runtime
- [AdminBro](https://www.npmjs.com/package/admin-bro) — Auto-generated admin panel, now with Koa support. · area: web-frameworks
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 5.10 adds optimistic concurrency. · area: databases-orms
- [fastify](https://www.npmjs.com/package/fastify) — Performance-focused web framework discussed on the podcast. · area: web-frameworks
- [np](https://github.com/sindresorhus/np) — Better npm publish. · area: build-tooling
- [caterpillar](https://github.com/bevry/caterpillar) — Logging system; 6.4 released. · area: observability
- [grant](https://github.com/simov/grant) — OAuth proxy; 5.4 released. · area: security
- [mongoose-execution-time](https://github.com/sabljakovich/mongoose-execution-time) — Query timing plugin. · area: observability
- [file-type](https://github.com/sindresorhus/file-type) — File type detection from bytes. · area: utilities
- [evt](https://github.com/garronej/evt) — Type-safe event emitter. · area: utilities

## Worth learning next

- Buffers, DataView and typed arrays for parsing binary formats.
- Optimistic concurrency control with version keys in document databases.

## Source

- Issue on the web: https://nodeweekly.com/issues/354
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17454c3f0136b5f0)
