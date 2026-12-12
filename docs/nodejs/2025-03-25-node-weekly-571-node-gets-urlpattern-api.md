---
title: "Node Weekly #571: Node gets the URLPattern API"
source: "Node Weekly"
date: 2025-03-25
topic: nodejs
tags: [node-weekly, urlpattern, corepack, bun, testing, rate-limiting]
link: "https://nodeweekly.com/issues/571"
gmail_thread: "195ce08d7d73ee08"
---

## Summary

Node's TSC voted to stop shipping Corepack with future Node releases, though it stays available as a separate install. Cloudflare's team explains the URLPattern API they built into the Ada URL parser, now in Node 23.8+. Also covered: Bun 1.2.6's Express and Fastify speedups, an MCP server for Node's debugger, Errsole.js logging, SuperTest 7.1 and rate-limiter-flexible 6.2.

## Key takeaways

- Corepack will be removed from future Node releases; install it separately (`npm i -g corepack`) if you rely on it for pnpm or Yarn.
- URLPattern (Node 23.8+) matches URLs against route-style patterns using the same API as browsers, implemented in Ada.
- Bun 1.2.6 speeds up Express and Fastify, improves `node:crypto` and starts supporting `node:test`.
- rate-limiter-flexible 6.2 adds SQLite as a storage backend alongside Redis, Postgres, MongoDB and memory.
- NATS.js 3.0 is a major refactor covering Node, Deno, Bun and WebSockets in one client.
- Next.js patched a critical middleware bypass; update if you rely on middleware for auth.

## Links

### Featured

- [Node.js TSC Votes to Stop Distributing Corepack](https://socket.dev/blog/node-js-tsc-votes-to-stop-distributing-corepack) — Corepack will be dropped from future Node releases but remain installable (summary from the issue)
- [Corepack docs](https://nodejs.org/api/corepack.html) — Node's documentation for Corepack (summary from the issue)
- [TSC vote comment](https://github.com/nodejs/TSC/pull/1697#issuecomment-2737093616) — The TSC pull request where the vote happened (summary from the issue)
- [New URLPattern API Brings Improved Pattern Matching to Node](https://blog.cloudflare.com/improving-web-standards-urlpattern/) — Cloudflare explains implementing URLPattern in Ada for Node 23.8+ (summary from the issue)
- [URLPattern spec](https://urlpattern.spec.whatwg.org/) — The WHATWG URLPattern standard (summary from the issue)
- [Ada URL parser](https://github.com/ada-url/ada) — The fast URL parser used by Node (summary from the issue)

### In brief

- [Bun 1.2.6](https://bun.sh/blog/bun-v1.2.6) — Faster Express and Fastify, better node:crypto and initial node:test support (summary from the issue)
- [MCP Node.js Debugger](https://github.com/hyperdrive-eng/mcp-nodejs-debugger) — Exposes Node's debugger to AI coding tools through MCP (summary from the issue)

### Articles

- [Node Now Supports TypeScript Natively](https://nodesource.com/blog/Node.js-Supports-TypeScript-Natively) — NodeSource's overview of Node's native TypeScript support (summary from the issue)
- [Building Node.js on Windows with clang-cl](https://joyeecheung.github.io/blog/2025/02/16/building-nodejs-on-windows-with-clang-cl/) — Joyee Cheung walks through building Node on Windows with clang-cl (summary from the issue)

### Code and tools

- [Errsole.js](https://github.com/errsole/errsole.js) — Collects, stores and shows Node app logs, with SQLite to Postgres/MongoDB storage (summary from the issue)
- [SuperTest](https://github.com/ladjs/supertest) — Fluent HTTP assertions for API tests; 7.1 (summary from the issue)
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Per-key rate limiting and brute-force protection; 6.2 adds SQLite (summary from the issue)
- [gosync](https://github.com/stanNthe5/gosync) — Go-style channels and WaitGroup for Node (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — 4.89 supports the new text-to-speech and audio models (summary from the issue)
- [ESLint v9.23.0 released](https://eslint.org/blog/2025/03/eslint-v9.23.0-released/) — Adds full TypeScript syntax support to three core rules (summary from the issue)
- [NATS.js](https://github.com/nats-io/nats.js) — NATS messaging client; 3.0 unifies Node, Deno, Bun and WebSocket support (summary from the issue)
- [MongoDB Node.js Driver 6.15 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.15.0) — Adds custom AWS credential providers (summary from the issue)
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.13 (summary from the issue)
- [Verdaccio 6.1 release](https://github.com/verdaccio/verdaccio/releases/tag/v6.1.0) — Lightweight private npm registry (summary from the issue)
- [Mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bot library; 4.27 (summary from the issue)
- [NodeBB 4.2 release](https://github.com/NodeBB/NodeBB/releases/tag/v4.2.0) — Node-powered forum release (summary from the issue)

### Elsewhere in JavaScript

- [Runtime compatibility table](https://runtime-compat.unjs.io/) — Auto-updated table of which server runtimes support which APIs (summary from the issue)
- [Next.js patches critical middleware vulnerability](https://socket.dev/blog/next-js-patches-critical-middleware-vulnerability) — A flaw allowed bypassing middleware security checks (summary from the issue)
- [Agility: electricity tariff optimizer](https://github.com/robtweed/agility) — Rob Tweed's code that optimizes his electricity tariff use automatically (summary from the issue)
- [Make Bookmarklets](https://make-bookmarklets.com/) — Turns JavaScript into bookmarklet code (summary from the issue)
- [Building AI for a snake game with TensorFlow.js](https://www.docker.com/blog/leveraging-docker-with-tensorflow/) — Docker's post on simple AI for a snake game in JavaScript (summary from the issue)
- [A Lisp interpreter in 66 lines of JavaScript](https://intercaetera.com/posts/lisp-in-js/) — Building a tiny Lisp interpreter (summary from the issue)
- [WebAssembly components can replace JavaScript SDKs](https://www.edgee.cloud/blog/posts/wasm-component-is-the-new-sdk) — Argues Wasm components could replace per-language SDKs (summary from the issue)

## Packages and tools

- [corepack](https://www.npmjs.com/package/corepack) — Package-manager manager being unbundled from Node. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; URLPattern available from 23.8. · area: runtime
- [ada](https://github.com/ada-url/ada) — URL parser that implements URLPattern for Node. · area: http-networking
- [Bun](https://bun.sh/) — Runtime; 1.2.6 speeds up Express and Fastify. · area: runtime
- [mcp-nodejs-debugger](https://github.com/hyperdrive-eng/mcp-nodejs-debugger) — MCP server for Node's debugger. · area: ai-llm
- [errsole](https://github.com/errsole/errsole.js) — Logging with a built-in log viewer. · area: observability
- [supertest](https://github.com/ladjs/supertest) — HTTP assertions; 7.1. · area: testing
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Rate limiting; 6.2 adds SQLite. · area: security
- [gosync](https://github.com/stanNthe5/gosync) — Go-style concurrency primitives. · area: utilities
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.89. · area: ai-llm
- [eslint](https://eslint.org/) — Linter; 9.23. · area: build-tooling
- [nats](https://github.com/nats-io/nats.js) — NATS client; 3.0. · area: messaging-queues
- [mongodb](https://github.com/mongodb/node-mongodb-native) — MongoDB driver; 6.15. · area: databases-orms
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.13. · area: databases-orms
- [verdaccio](https://github.com/verdaccio/verdaccio) — Private npm registry; 6.1. · area: devops-infra
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bots; 4.27. · area: utilities
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 4.2. · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — React framework with a patched middleware bypass. · area: web-frameworks
- [Make Bookmarklets](https://make-bookmarklets.com/) — Bookmarklet generator. · area: utilities
- [@tensorflow/tfjs](https://www.npmjs.com/package/@tensorflow/tfjs) — Machine learning in JavaScript. · area: ai-llm

## Worth learning next

- Pin package managers without Corepack (packageManager field plus explicit installs in CI).
- URLPattern for lightweight routing in plain Node HTTP servers.
- Distributed rate limiting strategies with rate-limiter-flexible and Redis.

## Source

- Issue on the web: https://nodeweekly.com/issues/571
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/195ce08d7d73ee08)
