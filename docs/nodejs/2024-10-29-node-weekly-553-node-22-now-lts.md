---
title: "Node Weekly #553: Node 22 is now in LTS"
source: "Node Weekly"
date: 2024-10-29
topic: nodejs
tags: [node-weekly, nodejs-releases, machine-learning, streams, testing, aws-lambda]
link: "https://nodeweekly.com/issues/553"
gmail_thread: "192d998d0c822392"
---

## Summary

Transformers.js v3 brings Hugging Face models to Node, Deno, Bun and browsers with WebGPU support and over 1,200 ready models, while Node v22.11.0 "Jod" becomes the active LTS and Node v23.1.0 stabilizes JSON modules, import attributes and MockTimers. Articles cover `npm audit`, CRUD with Pongo, bytes vanishing when piping Node output, a mental model of streams and setting the default time zone. Tools include Tinybench 3, Fetch Mock 12, parse-xml 4.2, Dependency Cruiser, Google's Wireit and AutoCannon 8, plus serverless-express adding Express 5 support.

## Key takeaways

- Node 22.11.0 "Jod" is now the active LTS and is functionally close to 22.10; Node 23 stays Current until Node 24 in April/May 2025.
- Node 23.1 makes JSON modules, import attributes and the test runner's MockTimers stable.
- Transformers.js v3 runs embeddings, text generation and speech recognition (e.g. Whisper) in Node, with WebGPU acceleration.
- Writing large output to a pipe from Node can lose bytes if the process exits before stdout drains.
- Wireit adds caching, parallelism and watch mode to plain npm scripts.
- serverless-express 4.16 runs Express 5 apps on Lambda and API Gateway.

## Links

- [Transformers.js v3](https://huggingface.co/blog/transformersjs-v3) — Hugging Face's JS port of transformers adds WebGPU and runs on Node, Deno, Bun and browsers with 1,200+ models. (summary from the issue)
- [Transformers.js docs](https://huggingface.co/docs/transformers.js/en/index) — Documentation for the JavaScript port. (summary from the issue)
- [Transformers.js models](https://huggingface.co/models?library=transformers.js) — The 1,200+ models ready to run with the library. (summary from the issue)
- [whisper-small](https://huggingface.co/Xenova/whisper-small) — A speech recognition model available for Transformers.js. (summary from the issue)
- [Node v22.11.0 'Jod' Released; Becomes Active LTS Release](https://nodejs.org/en/blog/release/v22.11.0) — Node 22 moves from Current to LTS, largely the same as v22.10. (summary from the issue)
- [Node v23.1.0 (Current) Released](https://nodejs.org/en/blog/release/v23.1.0) — Stabilizes JSON modules, import attributes and MockTimers, and fixes Buffers over resizable ArrayBuffers. (summary from the issue)

### In brief

- [Understanding `npm audit` and Fixing Vulnerabilities](https://www.niraj.life/blog/understanding-npm-audit-fixing-vulnerabilities-nodejs/) — How `npm audit` checks dependencies against a vulnerability database and how to fix findings. (summary from the issue)
- [Bootstrapping CRUD with Pongo](https://event-driven.io/en/crud_with_pongo/) — Oskar Dudycz builds CRUD with Pongo's Mongo-style API over Postgres. (summary from the issue)
- [Pongo](https://github.com/event-driven-io/Pongo) — The Postgres-backed document library. (summary from the issue)
- [Node.js, Pipes, and Disappearing Bytes](https://sxlijin.github.io/2024-10-09-node-stdout-disappearing-bytes) — Why piping a Node app's output to another command can lose data. (summary from the issue)
- [Building a Mental Model of Node.js Streams](https://pavel-romanov.com/building-a-mental-model-of-nodejs-streams) — Pavel Romanov explains how to think about Node streams. (summary from the issue)
- [Setting the Default Time Zone in Node.js](https://www.stefanjudis.com/today-i-learned/set-the-default-time-zone-in-node-js/) — Stefan Judis on setting Node's default time zone. (summary from the issue)

### Code and tools

- [Tinybench 3.0](https://github.com/tinylibs/tinybench/releases/tag/v3.0.0) — A tiny benchmarking library using precise timers, by duration or iteration count. (summary from the issue)
- [Tinybench GitHub repo](https://github.com/tinylibs/tinybench) — Source for Tinybench. (summary from the issue)
- [Fetch Mock 12.0](https://www.wheresrhys.co.uk/fetch-mock/) — Mocks requests made with `fetch` in browsers, Node and workers. (summary from the issue)
- [parse-xml 4.2](https://github.com/rgrove/parse-xml) — A fast, compliant XML parser with no native dependencies, up to 28% faster in 4.2. (summary from the issue)
- [Dependency Cruiser 16.5](https://github.com/sverweij/dependency-cruiser) — Visualizes and validates project dependencies. (summary from the issue)
- [Dependency Cruiser real-world samples](https://github.com/sverweij/dependency-cruiser/blob/develop/doc/real-world-samples.md) — Dependency graphs for projects like Chalk, Yarn and React. (summary from the issue)
- [Wireit](https://github.com/google/wireit) — Google's extension to npm/Yarn scripts adding caching, parallelization and watch mode. (summary from the issue)
- [Wireit VS Code extension](https://marketplace.visualstudio.com/items?itemName=google.wireit) — Editor support for writing Wireit scripts. (summary from the issue)
- [match-sorter 7.0](https://github.com/kentcdodds/match-sorter) — Deterministic best-match filtering and sorting of arrays. (summary from the issue)
- [match-sorter live demo](https://codesandbox.io/p/sandbox/wyk856yo48?file=%2Findex.js) — A CodeSandbox demo. (summary from the issue)
- [AutoCannon 8.0](https://github.com/mcollina/autocannon) — Fast HTTP/1.1 benchmarking with pipelining, inspired by wrk. (summary from the issue)

### Releases

- [serverless-express 4.16](https://github.com/CodeGenieApp/serverless-express) — Runs Express on Lambda, API Gateway and Lambda@Edge, now with Express 5 support. (summary from the issue)
- [Execa 9.5](https://github.com/sindresorhus/execa) — Can now append to a file when redirecting stdout or stderr. (summary from the issue)
- [Medusa 2.0](https://medusajs.com/blog/v2-release/) — Major release of the Node-based ecommerce platform. (summary from the issue)
- [YouTube.js 11.0](https://github.com/LuanRT/YouTube.js) — Unofficial client for YouTube's private API. (summary from the issue)
- [Mineflayer 4.23](https://github.com/PrismarineJS/mineflayer) — Build Minecraft bots in JavaScript. (summary from the issue)
- [Faker 9.1](https://github.com/faker-js/faker) — Fake data generation. (summary from the issue)
- [AVA 6.2](https://github.com/avajs/ava) — Popular Node test runner. (summary from the issue)
- [Opossum 8.2](https://github.com/nodeshift/opossum) — Circuit breaker library. (summary from the issue)

## Packages and tools

- [@huggingface/transformers](https://huggingface.co/blog/transformersjs-v3) — Transformers.js; v3 adds WebGPU and Node/Deno/Bun support. · area: ai-llm
- [Node.js](https://nodejs.org/en/blog/release/v22.11.0) — Runtime; 22.11.0 becomes active LTS and 23.1.0 stabilizes JSON modules. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; npm audit explained. · area: security
- [pongo](https://github.com/event-driven-io/Pongo) — Mongo-style API on Postgres. · area: databases-orms
- [tinybench](https://github.com/tinylibs/tinybench) — Benchmarking library; 3.0 released. · area: testing
- [fetch-mock](https://www.wheresrhys.co.uk/fetch-mock/) — fetch mocking; 12.0 released. · area: testing
- [@rgrove/parse-xml](https://github.com/rgrove/parse-xml) — XML parser; 4.2 up to 28% faster. · area: utilities
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser) — Dependency visualization; 16.5 released. · area: build-tooling
- [wireit](https://github.com/google/wireit) — Smarter npm scripts. · area: build-tooling
- [match-sorter](https://github.com/kentcdodds/match-sorter) — Best-match sorting; 7.0 released. · area: utilities
- [autocannon](https://github.com/mcollina/autocannon) — HTTP benchmarking; 8.0 released. · area: testing
- [@codegenie/serverless-express](https://github.com/CodeGenieApp/serverless-express) — Express on Lambda; 4.16 supports Express 5. · area: devops-infra
- [execa](https://github.com/sindresorhus/execa) — Process execution; 9.5 can append redirects. · area: cli-terminal
- [@medusajs/medusa](https://medusajs.com/blog/v2-release/) — Ecommerce platform; 2.0 released. · area: web-frameworks
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — YouTube API client; 11.0 released. · area: http-networking
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bots; 4.23 released. · area: utilities
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data; 9.1 released. · area: testing
- [ava](https://github.com/avajs/ava) — Test runner; 6.2 released. · area: testing
- [opossum](https://github.com/nodeshift/opossum) — Circuit breaker; 8.2 released. · area: utilities

## Worth learning next

- Running embedding models in-process with Transformers.js for semantic search in a Node service.
- Circuit breakers (Opossum) and retries for calls to flaky downstream services.
- Load testing an API with AutoCannon and reading latency percentiles.

## Source

- Issue on the web: https://nodeweekly.com/issues/553
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/192d998d0c822392)
