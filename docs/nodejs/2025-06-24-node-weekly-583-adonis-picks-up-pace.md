---
title: "Node Weekly #583: Adonis picks up the pace"
source: "Node Weekly"
date: 2025-06-24
topic: nodejs
tags: [node-weekly, adonisjs, serialization, worker-threads, nodejs-releases, hono]
link: "https://nodeweekly.com/issues/583"
gmail_thread: "197a2e7f2140377f"
---

## Summary

AdonisJS lays out its roadmap to v7 and a faster major-release cadence, with diagnostics channels, a type-safe URL builder, new encryption and notifications. Node 20.19.3 LTS makes Ed25519 and X25519 stable in WebCrypto, Bun 1.2.17 adds ahead-of-time bundling for server code, and Vite 7 is out. Articles benchmark JSON against binary serialization formats and explain worker threads, and the tools section covers SVGO 4, Hono 4.8 and LogTape 1.0.

## Key takeaways

- AdonisJS 7 will add diagnostics channel support, a type-safe URL builder, a new encryption layer, notifications and TanStack Query support.
- Node 20.19.3 LTS stabilizes Ed25519 and X25519 in WebCrypto and updates root certificates.
- Adam Faulkner's benchmarks compare JSON with protobuf and msgpack for Node serialization, a useful reference when payload size or CPU matters.
- MongoDB Memory Server lets you test MongoDB code against an in-memory instance.
- SVGO 4.0 changes default plugins and the public API and ships dual ESM/CJS.
- Hono 4.8 adds route helpers, JSX streaming, CORS improvements and a static site generation plugin system.

## Links

### Featured

- [The Roadmap to AdonisJS 7](https://adonisjs.com/blog/roadmap-to-adonisjs-7) — Romain Lanz on Adonis's plans and faster major releases (summary from the issue)
- [AdonisJS 7 feedback discussion](https://github.com/orgs/adonisjs/discussions/4960) — Where the team invites feedback on the roadmap (summary from the issue)
- [Reddit comparison comment](https://www.reddit.com/r/node/comments/1kwdvt5/honojs_vs_fastify/munqm7q/) — A Reddit comment comparing Node frameworks, cited in the issue (summary from the issue)

### In brief

- [Node v20.19.3 (LTS)](https://nodejs.org/en/blog/release/v20.19.3) — Stable Ed25519 and X25519 in WebCrypto plus cert and dependency updates (summary from the issue)
- [Bun v1.2.17](https://bun.sh/blog/bun-v1.2.17) — Ahead-of-time bundling for server code and more Node compatibility (summary from the issue)
- [Announcing Vite 7](https://vite.dev/blog/announcing-vite7.html) — Vite 7.0 release post (summary from the issue)

### Articles and videos

- [Worker Threads: A Guide to Multithreading in Node](https://nodesource.com/blog/worker-threads-nodejs-multithreading-in-javascript) — NodeSource explains when and how to use worker threads (summary from the issue)
- [Benchmarking Serialization Approaches in Node](https://adamfaulkner.github.io/serialization_from_nodejs.html) — Adam Faulkner compares JSON, protobuf and msgpack (summary from the issue)
- [Tips for Making Regular Expressions Easier to Use in JavaScript](https://2ality.com/2025/06/javascript-regexp-tips.html) — Axel Rauschmayer on more readable regexes (summary from the issue)
- [Generating Playwright Tests With AI](https://www.youtube.com/watch?v=MIlcVo1x3Is) — Stefan Judis tries the Playwright MCP server to generate tests (summary from the issue)
- [Testing MongoDB in Node with the MongoDB Memory Server](https://blog.appsignal.com/2025/06/18/testing-mongodb-in-node-with-the-mongodb-memory-server.html) — Camilo Reyes on in-memory MongoDB for tests (summary from the issue)
- [Bridging CommonJS and ESM in Node.js](https://www.youtube.com/watch?v=YRueCer2kig) — Joyee Cheung's talk on CJS and ESM interop (summary from the issue)
- [Building a RAG System with Node and OpenAI](https://www.zignuts.com/blog/build-rag-system-nodejs-openai) — Deep Panchal's retrieval-augmented generation walkthrough (summary from the issue)

### Code and tools

- [SVGO](https://svgo.dev/) — Node-powered SVG optimizer as CLI, library or web tool; 4.0 (summary from the issue)
- [SVGOMG](https://jakearchibald.github.io/svgomg/) — Web interface for SVGO (summary from the issue)
- [SVGO 4.0 release notes](https://github.com/svg/svgo/releases/tag/v4.0.0) — New defaults, API changes and dual ESM/CJS (summary from the issue)
- [Hono 4.8 release](https://github.com/honojs/hono/releases/tag/v4.8.0) — Route helpers, JSX streaming, CORS and SSG plugins (summary from the issue)
- [LogTape 1.0.0](https://hackers.pub/@hongminhee/2025/announcing-logtape-1-0) — Universal logging for Node, browsers and edge, aimed at library authors (summary from the issue)
- [LogTape intro](https://logtape.org/intro) — LogTape documentation (summary from the issue)
- [zx 8.6 release](https://github.com/google/zx/releases/tag/8.6.0) — Google's shell scripting tool (summary from the issue)
- [Typegoose](https://github.com/typegoose/typegoose) — Mongoose models as TypeScript classes; 12.17 (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — Official OpenAI SDK; 5.7 (summary from the issue)
- [Electron](https://github.com/electron/electron) — Desktop app framework; 37.0 (summary from the issue)
- [BullMQ](https://github.com/taskforcesh/bullmq) — Redis-based distributed queue; 5.56 (summary from the issue)
- [Mocha](https://github.com/mochajs/mocha) — Test framework; 11.7 (summary from the issue)

### Elsewhere in JavaScript

- [Exploring JavaScript (ES2025 Edition)](https://exploringjs.com/js/) — Axel Rauschmayer's book, free to read online (summary from the issue)
- [Porffor talk](https://www.youtube.com/watch?v=RU5N5O-O5Zw) — How the Porffor ahead-of-time JS compiler works (summary from the issue)
- [Porffor](https://porffor.dev/) — Project site for the AOT JavaScript compiler (summary from the issue)
- [syntax-highlight element](https://andreruffert.github.io/syntax-highlight-element/) — Custom element using the CSS Custom Highlight API (summary from the issue)
- [What's new in Git 2.50.0](https://about.gitlab.com/blog/what-s-new-in-git-2-50-0/) — GitLab's look at Git 2.50 (summary from the issue)
- [Highlights from Git 2.50](https://github.blog/open-source/git/highlights-from-git-2-50/) — GitHub's roundup of the release (summary from the issue)
- [JSON module scripts are now Baseline Newly Available](https://web.dev/blog/json-imports-baseline-newly-available) — JSON imports now work across browsers (summary from the issue)

## Packages and tools

- [AdonisJS](https://adonisjs.com/blog/roadmap-to-adonisjs-7) — TypeScript-first web framework heading to v7. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 20.19.3 LTS stabilizes Ed25519/X25519. · area: runtime
- [Bun](https://bun.sh/) — Runtime; 1.2.17 adds AOT server bundling. · area: runtime
- [vite](https://vite.dev/blog/announcing-vite7.html) — Frontend build tool; 7.0. · area: build-tooling
- [protobufjs](https://www.npmjs.com/package/protobufjs) — Protocol Buffers for JavaScript. · area: utilities
- [@msgpack/msgpack](https://www.npmjs.com/package/@msgpack/msgpack) — MessagePack encoder and decoder. · area: utilities
- [@playwright/mcp](https://www.npmjs.com/package/@playwright/mcp) — Playwright MCP server for AI-generated tests. · area: testing
- [mongodb-memory-server](https://www.npmjs.com/package/mongodb-memory-server) — In-memory MongoDB for tests. · area: testing
- [svgo](https://github.com/svg/svgo) — SVG optimizer; 4.0. · area: build-tooling
- [hono](https://hono.dev/) — Web Standards framework; 4.8. · area: web-frameworks
- [logtape](https://logtape.org/intro) — Universal logging; 1.0. · area: observability
- [zx](https://github.com/google/zx) — Shell scripting; 8.6. · area: cli-terminal
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — Class-based Mongoose models; 12.17. · area: databases-orms
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 5.7. · area: ai-llm
- [electron](https://github.com/electron/electron) — Desktop framework; 37.0. · area: frontend-ui
- [bullmq](https://github.com/taskforcesh/bullmq) — Redis queue; 5.56. · area: messaging-queues
- [mocha](https://github.com/mochajs/mocha) — Test framework; 11.7. · area: testing
- [Porffor](https://porffor.dev/) — AOT JavaScript compiler. · area: build-tooling

## Worth learning next

- Pick a wire format for service-to-service calls using the serialization benchmarks (JSON vs msgpack vs protobuf).
- diagnostics_channel in Node and how frameworks like Adonis use it for tracing.
- Worker threads versus child processes for CPU-heavy tasks.

## Source

- Issue on the web: https://nodeweekly.com/issues/583
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/197a2e7f2140377f)
