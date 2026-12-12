---
title: "Node Weekly #589: How JSON.stringify is about to get much faster"
source: "Node Weekly"
date: 2025-08-05
topic: nodejs
tags: [node-weekly, v8, performance, typescript, npm, trusted-publishing]
link: "https://nodeweekly.com/issues/589"
gmail_thread: "1987b689a0117a81"
---

## Summary

V8 explains how it made `JSON.stringify` more than twice as fast, a gain Node will pick up once it moves to V8 13.8. Node 24.5.0 brings OpenSSL 3.5, unflagged Wasm modules and HTTP proxy support, while Node 22.18 LTS turns on TypeScript type stripping by default and TypeScript 5.9 ships. The issue also notes npm's trusted publishing via OIDC reaching GA and pnpm 10.14's ability to install and pin JavaScript runtimes.

## Key takeaways

- V8's `JSON.stringify` work roughly doubles serialisation speed; Node gets it with V8 13.8.
- Node 24.5.0 updates OpenSSL to 3.5, unflags `--experimental-wasm-modules` and adds proxy support to `node:http`/`node:https`.
- Node 22.18 LTS enables type stripping by default, so `.ts` files with erasable syntax run directly (still experimental).
- npm trusted publishing with OIDC is GA: CI can publish without long-lived npm tokens.
- pnpm 10.14 can declare Node, Deno or Bun versions in `package.json` and download and pin them.
- TypeScript 5.9 adds `import defer` and `--module node20`; 6.0 will bridge to the Go-native compiler.

## Links

- [How V8 is Making JSON.stringify More Than Twice as Fast](https://v8.dev/blog/json-stringify) — The V8 team's write-up of the optimisations that doubled `JSON.stringify` speed. (summary from the issue)
- [Node.js v24.5.0 (Current) Released](https://nodejs.org/en/blog/release/v24.5.0) — OpenSSL 3.5, unflagged Wasm modules and proxy support in `node:http`/`node:https`. (summary from the issue)
- [Announcing TypeScript 5.9](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9/) — Adds `import defer`, `--module node20` and expandable hovers, and previews TypeScript 6.0. (summary from the issue)
- [TypeScript 5.9: import defer](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9/#support-for-import-defer) — Section on deferred module evaluation. (summary from the issue)
- [TypeScript 5.9: --module node20](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9/#support-for---module-node20) — Section on the stable Node 20 module mode. (summary from the issue)
- [A 10x faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/) — The native Go port that TypeScript 6.0 leads into. (summary from the issue)
- [Node.js v22.18 (LTS)](https://nodejs.org/en/blog/release/v22.18.0) — LTS release with TypeScript type stripping on by default, still marked experimental. (summary from the issue)

### In brief

- [npm trusted publishing with OIDC is generally available](https://github.blog/changelog/2025-07-31-npm-trusted-publishing-with-oidc-is-generally-available/) — CI/CD workflows can now publish to npm using OIDC instead of tokens. (summary from the issue)
- [NPKILL](https://npkill.js.org/) — Tool for finding and deleting `node_modules` folders, nearing 1.0. (summary from the issue)
- [NPKILL's future beyond node_modules](https://imzaldih.com/en/post/npkill-future-beyond-node-modules/) — The author's plans to clean up other kinds of developer clutter. (summary from the issue)
- [npm creator available for hire](https://x.com/izs/status/1950986951227744564) — Isaac Z. Schlueter announces he is looking for work, apparently having left vlt. (summary from the issue)
- [Modern Node.js Patterns for 2025](https://kashw1n.com/blog/nodejs-2025/) — A roundup of recent Node features that is circulating again. (summary from the issue)

### Code and tools

- [pnpm 10.14](https://pnpm.io/blog/releases/10.14) — Lets you declare Node, Deno or Bun versions in `package.json` and have pnpm download and pin them. (summary from the issue)
- [Dependency Cruiser](https://github.com/sverweij/dependency-cruiser) — Validates and visualises module dependencies, now at 17. (summary from the issue)
- [Dependency Cruiser real-world samples](https://github.com/sverweij/dependency-cruiser/blob/main/doc/real-world-samples.md) — Example dependency graphs for projects like Chalk, Yarn and React. (summary from the issue)
- [pgline](https://github.com/stanNthe5/pgline) — A new TypeScript Postgres driver that claims strong speed, with benchmarks in its README. (summary from the issue)
- [Express Slow Down](https://github.com/express-rate-limit/express-slow-down) — Middleware that slows repeated requests to sensitive endpoints, now at 3.0. (summary from the issue)
- [aws-lambda-fastify](https://github.com/fastify/aws-lambda-fastify) — Runs Fastify apps on Lambda using `inject`, now at 6.0. (summary from the issue)
- [ioredis](https://github.com/redis/ioredis) — Full-featured Redis client, now at 5.7. (summary from the issue)
- [node-redis](https://github.com/redis/node-redis) — Official Redis client for Node, now at 5.8. (summary from the issue)
- [CsvToMarkdownTable](https://github.com/donatj/CsvToMarkdownTable) — Converts CSV into Markdown tables, now at 1.6. (summary from the issue)
- [openai-node](https://github.com/openai/openai-node) — Official OpenAI library, now at 5.11. (summary from the issue)
- [Mongoose 8.17 release](https://github.com/Automattic/mongoose/releases/tag/8.17.0) — MongoDB object modelling library. (summary from the issue)
- [InversifyJS 7.7 release](https://github.com/inversify/InversifyJS/releases/tag/v7.7.0) — Lightweight inversion-of-control container. (summary from the issue)
- [Undici 7.13 release](https://github.com/nodejs/undici/releases/tag/v7.13.0) — Node's HTTP client library. (summary from the issue)
- [Chalk](https://github.com/chalk/chalk) — Terminal string styling, now at 5.5. (summary from the issue)
- [noblox.js](https://noblox.js.org/) — Node API wrapper for Roblox, now at 7.0. (summary from the issue)
- [node-gtk](https://github.com/romgrk/node-gtk) — GTK bindings for Node, reaching 1.0. (summary from the issue)
- [Hono Node.js adapter](https://github.com/honojs/node-server) — Runs Hono apps on Node, now at 1.18. (summary from the issue)

### Elsewhere in the ecosystem

- [Deno vs Oracle trademark fight video](https://www.youtube.com/watch?v=_tGwOv3scKw) — Short Deno video summarising the JavaScript trademark dispute. (summary from the issue)
- [javascript.tm](https://javascript.tm/) — Open letter asking Oracle to release the JavaScript trademark. (summary from the issue)
- [What's new in ViteLand, July 2025](https://voidzero.dev/posts/whats-new-jul-2025) — Updates on Vite 7.0, Rolldown, Oxlint, Vitest and related tools. (summary from the issue)
- [Compile Svelte 5 in your head](https://lihautan.com/compile-svelte-5-in-your-head) — Explains what the Svelte compiler does to your code. (summary from the issue)
- [Rust, Python and TypeScript: the new trifecta](https://smallcultfollowing.com/babysteps/blog/2025/07/31/rs-py-ts-trifecta/) — A prediction that these three languages will dominate. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; JSON.stringify is more than 2x faster from V8 13.8. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; 24.5.0 adds OpenSSL 3.5 and HTTP proxy support, 22.18 enables type stripping by default. · area: runtime
- [TypeScript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 5.9 adds import defer and --module node20. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager; trusted publishing with OIDC is GA. · area: security
- [npkill](https://npkill.js.org/) — Finds and deletes node_modules folders; nearing 1.0. · area: cli-terminal
- [vlt](https://www.vlt.sh/) — Package manager company associated with npm's creator. · area: build-tooling
- [pnpm](https://pnpm.io/) — Package manager; 10.14 installs and pins Node, Deno or Bun runtimes. · area: build-tooling
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser) — Validates and visualises dependencies; 17 released. · area: build-tooling
- [pgline](https://github.com/stanNthe5/pgline) — Fast TypeScript Postgres driver. · area: databases-orms
- [express-slow-down](https://github.com/express-rate-limit/express-slow-down) — Slows repeated requests in Express; 3.0 released. · area: security
- [@fastify/aws-lambda](https://github.com/fastify/aws-lambda-fastify) — Fastify on AWS Lambda; 6.0 released. · area: devops-infra
- [ioredis](https://github.com/redis/ioredis) — Redis client; 5.7 released. · area: databases-orms
- [redis](https://github.com/redis/node-redis) — Official node-redis client; 5.8 released. · area: databases-orms
- [CsvToMarkdownTable](https://github.com/donatj/CsvToMarkdownTable) — CSV to Markdown table converter; 1.6 released. · area: utilities
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; 5.11 released. · area: ai-llm
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.17 released. · area: databases-orms
- [inversify](https://github.com/inversify/InversifyJS) — IoC/dependency injection container; 7.7 released. · area: utilities
- [undici](https://github.com/nodejs/undici) — Node's HTTP client; 7.13 released. · area: http-networking
- [chalk](https://github.com/chalk/chalk) — Terminal string styling; 5.5 released. · area: cli-terminal
- [noblox.js](https://noblox.js.org/) — Roblox API wrapper; 7.0 released. · area: http-networking
- [node-gtk](https://github.com/romgrk/node-gtk) — GTK bindings for Node; 1.0 released. · area: frontend-ui
- [@hono/node-server](https://github.com/honojs/node-server) — Node adapter for Hono; 1.18 released. · area: web-frameworks
- [Vite](https://www.npmjs.com/package/vite) — Frontend build tool; 7.0 covered in the ViteLand update. · area: build-tooling

## Worth learning next

- Moving npm publishing in CI to OIDC trusted publishing and removing stored tokens.
- Running TypeScript directly with Node type stripping: what syntax is allowed and where a build is still needed.
- Serialisation costs in hot paths: measuring JSON.stringify against schema-based serialisers.

## Source

- Issue on the web: https://nodeweekly.com/issues/589
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1987b689a0117a81)
