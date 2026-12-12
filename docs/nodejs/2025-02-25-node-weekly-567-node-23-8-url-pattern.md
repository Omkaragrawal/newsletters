---
title: "Node Weekly #567: Node 23.8 introduces the URL Pattern API"
source: "Node Weekly"
date: 2025-02-25
topic: nodejs
tags: [node-weekly, nodejs-releases, urlpattern, typescript, weak-references, ai-agents]
link: "https://nodeweekly.com/issues/567"
gmail_thread: "1953db044ece9baf"
---

## Summary

Node 23.8 adds `--use-system-ca`, a URL Pattern API, initial zstd support in `node:zlib` and a timezone data update. James Long explores weak references with WeakMap and WeakRef, and Ben Howdle shares how his team migrated 160K lines of JavaScript to TypeScript without downtime. Also: a compatibility test suite for edge platforms, Deno 2.2, two TypeScript type-stripping explainers, and tools like upfetch and the Mastra AI framework.

## Key takeaways

- Node 23.8 can use the operating system's certificate store via `--use-system-ca`, handy for corporate CAs.
- `URLPattern` lands in Node 23.8 for matching URLs against route-like patterns, the same API browsers have.
- `node:zlib` gains initial zstd compression support.
- Node 18 gets 18.20.7, and its maintenance ends in a couple of months, so plan upgrades.
- A test suite by Pooya Parsa measures how Node-compatible Cloudflare Workers, Vercel Edge and Deno Deploy are.
- TC39 moved Float16Array and RegExp escaping forward, and ESLint now lints CSS; Create React App is officially deprecated.

## Links

### Featured

- [Subverting Control with Weak References](https://jlongster.com/weak-refs) — James Long on using WeakMap and WeakRef so references don't block garbage collection (summary from the issue)
- [MDN: WeakRef](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakRef) — Reference docs for WeakRef (summary from the issue)
- [Node v23.8.0 (Current) Released](https://nodejs.org/en/blog/release/v23.8.0) — Adds `--use-system-ca`, URL Pattern, tz data updates and initial zstd in zlib (summary from the issue)
- [MDN: URL Pattern API](https://developer.mozilla.org/en-US/docs/Web/API/URL_Pattern_API) — Docs for the URLPattern API Node now implements (summary from the issue)
- [Migrating 160K Lines of Production JS to TypeScript Without Downtime](https://benhowdle.im/migrating-js-to-ts-zero-downtime.html) — Ben Howdle covers motivation, strategy and tooling for an incremental migration (summary from the issue)

### In brief

- [platform-node-compat](https://github.com/pi0/platform-node-compat) — Pooya Parsa's suite testing Node API compatibility on edge platforms (summary from the issue)
- [platform-node-compat results](https://platform-node-compat.pi0.workers.dev/) — Published compatibility results per platform (summary from the issue)
- [Deno 2.2 improves dependency management](https://socket.dev/blog/deno-2-2-improves-dependency-management-and-expands-nodejs-compatibility) — Deno 2.2 expands Node compatibility and improves dependency handling (summary from the issue)
- [Node v18.20.7 (LTS)](https://nodejs.org/en/blog/release/v18.20.7) — A v18 release with maintenance ending soon (summary from the issue)
- [A Demo of Running TypeScript Directly in Node.js](https://2ality.com/2025/02/nodejs-type-stripping-demo.html) — Axel Rauschmayer builds a package whose bin script is TypeScript with no transpile step (summary from the issue)
- [nodejs-type-stripping demo repo](https://github.com/rauschma/nodejs-type-stripping) — The example repository for the demo (summary from the issue)
- [Why TypeScript 5.8's --erasableSyntaxOnly Matters](https://www.totaltypescript.com/erasable-syntax-only) — Matt Pocock on the flag that disables non-erasable TypeScript features (summary from the issue)
- [Building a Simple Interactive CLI App with Node.js](https://www.robinwieruch.de/node-js-cli/) — Robin Wieruch walks through an interactive TypeScript CLI (summary from the issue)
- [The Life of a Prisma Postgres Query](https://www.prisma.io/blog/cloudflare-unikernels-and-bare-metal-life-of-a-prisma-postgres-query) — Prisma traces a query through Cloudflare, unikernels and bare metal (summary from the issue)
- [Node.js Tracing with N|Solid](https://nodesource.com/blog/tracing-nodejs) — NodeSource on tracing for visibility and performance (summary from the issue)
- [How to Refactor Code with GitHub Copilot](https://github.blog/ai-and-ml/github-copilot/how-to-refactor-code-with-github-copilot/) — GitHub's guide to refactoring with Copilot (summary from the issue)

### Code and tools

- [upfetch](https://github.com/L-Blondy/up-fetch) — Fetch client builder with schema validation, response parsing and type safety (summary from the issue)
- [Mastra](https://mastra.ai/) — TypeScript AI framework from ex-Gatsby developers for agents with tasks, knowledge bases and memory (summary from the issue)
- [Mastra GitHub repo](https://github.com/mastra-ai/mastra) — Source for Mastra (summary from the issue)
- [@discordjs/opus](https://github.com/discordjs/opus) — Native libopus bindings for Node; 0.10 (summary from the issue)
- [chess.js](https://github.com/jhlywa/chess.js) — Chess move generation and validation with check/mate detection; 1.1 (summary from the issue)
- [node-cron](https://github.com/kelektiv/node-cron) — Run functions on cron schedules; 4.1 (summary from the issue)
- [Mercurius](https://github.com/mercurius-js/mercurius) — GraphQL server for Fastify; 16.1 (summary from the issue)
- [docx](https://github.com/dolanmiu/docx) — Generate Word files from JavaScript; 9.2 (summary from the issue)
- [Middy](https://github.com/middyjs/middy) — Middleware engine for AWS Lambda; 6.1 (summary from the issue)
- [Faker](https://github.com/faker-js/faker) — Fake data generator; 9.5 (summary from the issue)
- [Bunchee](https://github.com/huozhi/bunchee) — Zero-config bundler for npm packages; 6.4 (summary from the issue)
- [Secretlint](https://github.com/secretlint/secretlint) — Stops credentials from being committed; 9.2 (summary from the issue)
- [Colyseus](https://github.com/colyseus/colyseus) — WebSocket multiplayer game framework; 0.16 (summary from the issue)
- [file-type](https://github.com/sindresorhus/file-type) — Detects file types from data or streams; 20.2 (summary from the issue)
- [Light My Request](https://github.com/fastify/light-my-request) — Fake HTTP injection for testing; 6.6 (summary from the issue)
- [JZZ](https://jazz-soft.net/doc/JZZ/) — MIDI library for Node and browsers; 1.9 (summary from the issue)

### Elsewhere in JavaScript

- [TC39 advances proposals](https://socket.dev/blog/tc39-advances-3-proposals-to-stage-4-regexp-escaping-float16array-and-redeclarable-global-eval) — Float16Array, RegExp escaping and others move forward at TC39 (summary from the issue)
- [ESLint now officially supports CSS](https://eslint.org/blog/2025/02/eslint-css-support/) — ESLint adds CSS linting after JSON and Markdown (summary from the issue)
- [Sunsetting Create React App](https://react.dev/blog/2025/02/14/sunsetting-create-react-app) — The React team officially deprecates CRA (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 23.8 adds URLPattern, --use-system-ca and zstd in zlib. · area: runtime
- [Deno](https://deno.com/) — Runtime; 2.2 improves dependency management and Node compatibility. · area: runtime
- [TypeScript](https://www.npmjs.com/package/typescript) — 5.8 adds --erasableSyntaxOnly. · area: build-tooling
- [platform-node-compat](https://github.com/pi0/platform-node-compat) — Node API compatibility tests for edge platforms. · area: testing
- [up-fetch](https://github.com/L-Blondy/up-fetch) — Typed fetch client builder. · area: http-networking
- [mastra](https://github.com/mastra-ai/mastra) — TypeScript framework for AI agents. · area: ai-llm
- [@discordjs/opus](https://github.com/discordjs/opus) — libopus bindings; 0.10. · area: utilities
- [chess.js](https://github.com/jhlywa/chess.js) — Chess rules engine; 1.1. · area: utilities
- [cron](https://github.com/kelektiv/node-cron) — Cron scheduling; 4.1. · area: utilities
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 16.1. · area: web-frameworks
- [docx](https://github.com/dolanmiu/docx) — Word document generation; 9.2. · area: utilities
- [middy](https://github.com/middyjs/middy) — Lambda middleware engine; 6.1. · area: devops-infra
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data; 9.5. · area: testing
- [bunchee](https://github.com/huozhi/bunchee) — Package bundler; 6.4. · area: build-tooling
- [secretlint](https://github.com/secretlint/secretlint) — Secret scanning linter; 9.2. · area: security
- [colyseus](https://github.com/colyseus/colyseus) — Multiplayer framework; 0.16. · area: http-networking
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 20.2. · area: utilities
- [light-my-request](https://github.com/fastify/light-my-request) — HTTP injection for tests; 6.6. · area: testing
- [JZZ](https://jazz-soft.net/doc/JZZ/) — MIDI library; 1.9. · area: utilities
- [eslint](https://eslint.org/) — Linter now supporting CSS. · area: build-tooling

## Worth learning next

- URLPattern for routing and matching in plain Node code.
- Using `--use-system-ca` versus `NODE_EXTRA_CA_CERTS` in corporate environments.
- Incremental JS-to-TypeScript migration strategies (allowJs, checkJs, per-folder strictness).

## Source

- Issue on the web: https://nodeweekly.com/issues/567
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1953db044ece9baf)
