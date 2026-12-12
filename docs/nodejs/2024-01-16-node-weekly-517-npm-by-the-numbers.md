---
title: "Node Weekly #517: npm by the numbers"
source: "Node Weekly"
date: 2024-01-16
topic: nodejs
tags: [node-weekly, npm, nodejs-releases, benchmarking, testing, memory-leaks]
link: "https://nodeweekly.com/issues/517"
gmail_thread: "18d1351b258b144e"
---

## Summary

Socket's year-in-review of the npm registry opens the issue, alongside two Node releases: 21.6.0 improves the permission model and snapshot configuration, and 20.11.0 LTS gains `import.meta.dirname` and `import.meta.filename`. Nicholas Zakas introduces fsx as a modern filesystem API, and the tools section brings Tinybench, Fast-CSV 5, Automock and a cat-themed web app chaos tester.

## Key takeaways

- The npm registry passed about 2.5 million live packages in 2023, per Socket's retrospective.
- Node 20.11.0 LTS adds `import.meta.dirname` and `import.meta.filename`, the ES module equivalents of `__dirname` and `__filename`.
- Node 21.6.0 improves the experimental permission model, allows JSON-file configuration for snapshots, and adds three new events to the `net.createConnection` flow.
- Tinybench is a dependency-free benchmarking library using precise timers like `process.hrtime` and `performance.now`.
- Fast-CSV 5.0 keeps a streams-first design to limit memory use on large CSV files.
- web-worker 1.3 gives a web-compatible `Worker` on top of `worker_threads`, so isomorphic modules behave the same in Node and browsers.

## Links

- [npm in Review: A Retrospective in Numbers](https://socket.dev/blog/2023-npm-retrospective) — Socket's statistics on the npm registry in 2023: live package count, downloads and the most popular packages. (summary from the issue)
- [Node v21.6.0 (Current) Released](https://nodejs.org/en/blog/release/v21.6.0) — Release notes covering permission model improvements, JSON configuration for snapshots and new `net.createConnection` events. (summary from the issue)
- [Node.js permissions docs](https://nodejs.org/api/permissions.html#permissions) — Documentation for Node's experimental permission model, linked from the 21.6.0 item. (summary from the issue)
- [Introducing fsx: A Modern Filesystem API for JavaScript?](https://humanwhocodes.com/blog/2024/01/fsx-modern-filesystem-api-javascript/) — Nicholas C. Zakas explains where JavaScript filesystem APIs fall short and proposes fsx as a better design. (summary from the issue)
- [fsx on GitHub](https://github.com/humanwhocodes/fsx) — Source code for the fsx project. (summary from the issue)
- [Node v20.11.0 (LTS) Released](https://nodejs.org/en/blog/release/v20.11.0) — LTS release adding `import.meta.dirname` and `import.meta.filename` plus smaller tweaks. (summary from the issue)

### In brief

- [Syntax podcast: JS perf wins and new Node.js features with Yagiz Nizipli](https://syntax.fm/show/716/js-perf-wins-and-new-node-js-features-with-yagiz-nizipli) — Podcast episode on JavaScript performance work and new features in Node. (summary from the issue)
- [VPS showdown: DigitalOcean vs Linode vs Vultr](https://joshtronic.com/2024/01/07/vps-showdown-january-2024-digitalocean-vs-linode-vs-vultr/) — Josh Sherman's updated benchmark of three VPS providers; not Node-specific. (summary from the issue)
- [Daily planner with GitHub Actions](https://til.simonwillison.net/github-actions/daily-planner) — Simon Willison builds a daily planner from GitHub Actions, Issues and Pages. (summary from the issue)
- [Transcribing Audio on Cloudflare Workers with AssemblyAI](https://www.assemblyai.com/blog/transcribe-audio-cloudflare-workers-assemblyai-nodejs-typescript/) — Guide to running audio transcription through AssemblyAI from a Cloudflare Worker. (summary from the issue)
- [Preventing and Debugging Memory Leaks in Node](https://betterstack.com/community/guides/scaling-nodejs/high-performance-nodejs/nodejs-memory-leaks/) — A practical primer on avoiding and tracking down memory leaks in Node apps. (summary from the issue)

### Code and tools

- [Tinybench](https://github.com/tinylibs/tinybench) — Small, dependency-free benchmarking library that reports a range of statistics. (summary from the issue)
- [Fast-CSV 5.0](https://c2fo.github.io/fast-csv/) — Stream-based CSV parser and formatter built to keep memory low on big datasets; now at 5.0. (summary from the issue)
- [Fast-CSV on GitHub](https://github.com/C2FO/fast-csv) — Source repository for Fast-CSV. (summary from the issue)
- [wacat](https://github.com/mikesmallhelp/wacat) — Stress-tests web apps with random clicks and form submissions, like a cat walking over the keyboard. (summary from the issue)
- [Automock: getting started](https://automock.dev/docs/getting-started) — Docs for a TypeScript unit-testing library that auto-mocks a class's dependencies for Jest, Sinon or NestJS. (summary from the issue)
- [Automock on GitHub](https://github.com/automock/automock) — Source repository for Automock. (summary from the issue)
- [web-worker 1.3](https://www.npmjs.com/package/web-worker) — Consistent Web Worker API for Node (via worker_threads) and browsers. (summary from the issue)

### Releases

- [Piscina 4.3](https://github.com/piscinajs/piscina) — Fast worker thread pool. (summary from the issue)
- [Nock 13.5](https://github.com/nock/nock) — HTTP server mocking and expectations library. (summary from the issue)
- [Mongo Seeding 4.0](https://github.com/pkosiec/mongo-seeding/releases/tag/v4.0.0) — Tool for populating MongoDB databases. (summary from the issue)
- [find-my-way 8.1](https://github.com/delvedor/find-my-way) — High-performance HTTP router. (summary from the issue)
- [emoji-regex](https://github.com/mathiasbynens/emoji-regex) — Regular expression matching all emoji symbols. (summary from the issue)
- [hostile 1.4](https://github.com/feross/hostile) — Edit `/etc/hosts` programmatically. (summary from the issue)
- [Necord 6.6](https://github.com/necordjs/necord) — Build Discord bots with NestJS. (summary from the issue)
- [Prettier 3.2](https://prettier.io/blog/2024/01/12/3.2.0.html) — Release post for the code formatter's 3.2 version. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v21.6.0) — Runtime; 21.6.0 improves the permission model and snapshot config, and 20.11.0 LTS adds import.meta.dirname and import.meta.filename. · area: runtime
- [fsx](https://github.com/humanwhocodes/fsx) — Proposed modern filesystem API for JavaScript runtimes. · area: utilities
- [AssemblyAI](https://www.assemblyai.com/blog/transcribe-audio-cloudflare-workers-assemblyai-nodejs-typescript/) — Speech-to-text API used from Cloudflare Workers. · area: ai-llm
- [tinybench](https://github.com/tinylibs/tinybench) — Dependency-free benchmarking library. · area: testing
- [fast-csv](https://github.com/C2FO/fast-csv) — Streaming CSV parser and formatter; 5.0 released. · area: utilities
- [wacat](https://github.com/mikesmallhelp/wacat) — Random-input chaos tester for web apps. · area: testing
- [automock](https://github.com/automock/automock) — Automatic dependency mocking for unit tests with Jest, Sinon or NestJS. · area: testing
- [web-worker](https://www.npmjs.com/package/web-worker) — Web-compatible Worker for Node and browsers; 1.3 released. · area: runtime
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.3 released. · area: runtime
- [nock](https://github.com/nock/nock) — HTTP mocking library; 13.5 released. · area: testing
- [mongo-seeding](https://github.com/pkosiec/mongo-seeding/releases/tag/v4.0.0) — MongoDB seeding tool; 4.0 released. · area: databases-orms
- [find-my-way](https://github.com/delvedor/find-my-way) — HTTP router; 8.1 released. · area: http-networking
- [emoji-regex](https://github.com/mathiasbynens/emoji-regex) — Regex for emoji symbols. · area: utilities
- [hostile](https://github.com/feross/hostile) — Programmatic /etc/hosts editing; 1.4 released. · area: cli-terminal
- [necord](https://github.com/necordjs/necord) — Discord bots on NestJS; 6.6 released. · area: web-frameworks
- [Prettier](https://prettier.io/blog/2024/01/12/3.2.0.html) — Code formatter; 3.2 released. · area: build-tooling

## Worth learning next

- `import.meta.dirname` and `import.meta.filename` as a cleaner way to migrate CommonJS path code to ESM.
- Heap snapshots and other memory leak debugging techniques for long-running Node services.
- Node's permission model and what it can restrict today.

## Source

- Issue on the web: https://nodeweekly.com/issues/517
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18d1351b258b144e)
