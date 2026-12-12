---
title: "Node Weekly #611: An experimental Node environment in the browser"
source: "Node Weekly"
date: 2026-02-12
topic: nodejs
tags: [node-weekly, typescript, explicit-resource-management, eslint, http-clients, ai-llm]
link: "https://nodeweekly.com/issues/611"
gmail_thread: "19c532907320125b"
---

## Summary

TypeScript 6.0 beta opens the issue as a "clean up your tsconfig" release ahead of the Go-based TypeScript 7, followed by npmx, a better npm registry browser, and a thorough guide to making HTTP requests in Node. ESLint 10 removes eslintrc for good, Node 25.6.1 swaps in a faster CommonJS export lexer, and almostnode tries to run Node 20 in the browser. Other items cover `Symbol.dispose` and `using`, Transformers.js v4 preview, Ink 6.7, VineJS 4.3 and Shovel.js.

## Key takeaways

- TypeScript 6.0 beta flips defaults: `strict` true, `types` `[]`, `rootDir` `.`; expect tsconfig fixes before moving to 7.0.
- ESLint 10 drops the eslintrc system entirely and looks up config starting from each linted file, which helps monorepos.
- Node 25.6.1 adds the `merve` lexer for CommonJS named exports, about 25% faster than `cjs-module-lexer`.
- Node 24.13.1 LTS marks `crypto.hash` and `--build-snapshot` stable and adds Unicode 17 URL parsing.
- `using` with `Symbol.dispose` (Node 22.4+) closes connections and frees resources automatically at scope exit.
- For HTTP in Node, `fetch` covers most needs; timeouts, retries, streaming and mocking need deliberate handling, and Undici or `http` are there for lower-level control.
- VineJS 4.3 can convert validation schemas to JSON Schema.

## Links

### Top stories

- [TypeScript 6.0 beta](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0-beta/) — The tsconfig clean-up release bridging to TypeScript 7, with new defaults for `strict`, `types` and `rootDir`. (summary from the issue)
- [npmx: A Better npm Registry Package Browser](https://npmx.dev/) — A fast browser for the npm registry with better search, richer package pages and a comparison tool. (summary from the issue)
- [How to Make an HTTP Request in Node.js](https://nodejsdesignpatterns.com/blog/nodejs-http-request/) — Luciano Mammino covers `fetch`, timeouts, streaming, retries, concurrency, mocking and when to drop to Undici or `http`. (summary from the issue)

### In brief

- [PR: virtual file system module](https://github.com/nodejs/node/pull/61478) — Matteo Collina's work on a first-class VFS module that integrates with `fs`. (summary from the issue)
- [Node.js 25.6.1 (Current)](https://nodejs.org/en/blog/release/v25.6.1) — Release adding the `merve` CommonJS export lexer. (summary from the issue)
- [PR: merve speed-up](https://github.com/nodejs/node/pull/61456) — The change with the 25% speed improvement. (summary from the issue)
- [merve](https://github.com/nodejs/merve) — The new lexer for extracting named exports from CommonJS modules. (summary from the issue)
- [cjs-module-lexer](https://github.com/nodejs/cjs-module-lexer) — The previous lexer it replaces. (summary from the issue)
- [Node.js 24.13.1 (LTS)](https://nodejs.org/en/blog/release/v24.13.1) — Adds Unicode 17 URL parsing and stabilises `crypto.hash` and `--build-snapshot`. (summary from the issue)
- [ESLint v10.0.0 released](https://eslint.org/blog/2026/02/eslint-v10.0.0-released/) — Completes the removal of eslintrc and introduces file-relative config lookup. (summary from the issue)
- [Bun 1.3.9](https://bun.sh/blog/bun-v1.3.9) — Runs multiple package scripts in parallel or sequence, speeds up `Bun.markdown.react()` and adds SIMD regex acceleration. (summary from the issue)

### Articles

- [almostnode](https://almostnode.dev/) — A very experimental Node 20 runtime in the browser with npm package support and a live demo. (summary from the issue)
- [It's About to Get a Lot Easier For Your JavaScript to Clean Up After Itself](https://piccalil.li/blog/its-about-to-get-a-lot-easier-for-your-javascript-to-clean-up-after-itself/) — Mat Marquis explains `Symbol.dispose` and `using` for releasing resources. (summary from the issue)
- [Is Node.js Single-Threaded… Or Not?](https://nodesource.com/blog/is-nodejs-single-threaded-or-not) — A beginner-friendly, diagrammed look at Node's threading internals. (summary from the issue)

### Code and tools

- [Transformers.js v4 Preview](https://huggingface.co/blog/transformersjs-v4) — WebGPU-powered preview that lets Node run NLP, vision and audio models, installed from npm. (summary from the issue)
- [Ink 6.7](https://github.com/vadimdemedes/ink/releases/tag/v6.7.0) — React for terminal apps adds concurrent rendering and synchronized updates to reduce flicker. (summary from the issue)
- [VineJS 4.3](https://vinejs.dev/docs/introduction) — Fast, type-safe backend validation for form data and JSON. (summary from the issue)
- [VineJS v4.3.0 release](https://github.com/vinejs/vine/releases/tag/v4.3.0) — Adds conversion of schemas to JSON Schema. (summary from the issue)
- [Introducing Shovel.js](https://shovel.js.org/blog/introducing-shovel/) — Brian Kim's full-stack framework that models the server as a Service Worker and runs on Node, Bun and edge platforms. (summary from the issue)
- [DOCX 9.5.2](https://github.com/dolanmiu/docx/releases/tag/9.5.2) — First update in a while for the `.docx` generation library. (summary from the issue)
- [Prisma 7.4.0](https://github.com/prisma/prisma/releases/tag/7.4.0) — Adds a caching layer and partial index support. (summary from the issue)
- [Aedes 1.0](https://github.com/moscajs/aedes) — Barebones MQTT server that runs on any stream server. (summary from the issue)
- [Awilix 12.1](https://github.com/jeffijoe/awilix) — Inversion of control container for Node. (summary from the issue)
- [pnpm v10.29.3](https://github.com/pnpm/pnpm/releases/tag/v10.29.3) — Patch release of pnpm. (summary from the issue)
- [Orange ORM 5.0](https://github.com/alfateam/orange-orm/releases/tag/v5.0.0) — Major release of the ORM. (summary from the issue)

### Elsewhere in the ecosystem

- [broz](https://github.com/antfu/broz) — Anthony Fu's `npx` tool for taking clean screenshots of sites. (summary from the issue)
- [Shiki](https://shiki.style/) — The syntax highlighter from the same maintainer. (summary from the issue)
- [Promethee](https://codeberg.org/smnx/promethee) — UEFI bindings for JavaScript, so a bootloader can be written in JS and tested in QEMU. (summary from the issue)
- [Duktape](https://github.com/svaarala/duktape) — The embeddable JavaScript engine Promethee uses. (summary from the issue)
- [webpack 2026 roadmap](https://webpack.js.org/blog/2026-04-02-roadmap-2026/) — Plans for a universal multi-runtime target, loader-free TypeScript builds and plugin-free CSS modules. (summary from the issue)

## Packages and tools

- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0-beta/) — 6.0 beta with new tsconfig defaults. · area: build-tooling
- [npmx](https://npmx.dev/) — npm registry browser. · area: build-tooling
- [undici](https://www.npmjs.com/package/undici) — Node's HTTP client behind `fetch`, for lower-level control. · area: http-networking
- [merve](https://github.com/nodejs/merve) — Faster CommonJS export lexer now in Node 25.6.1. · area: runtime
- [cjs-module-lexer](https://github.com/nodejs/cjs-module-lexer) — Previous CommonJS export lexer. · area: runtime
- [Node.js](https://nodejs.org/en/blog/release/v24.13.1) — Runtime; 24.13.1 LTS stabilises `crypto.hash` and `--build-snapshot`. · area: runtime
- [eslint](https://eslint.org/blog/2026/02/eslint-v10.0.0-released/) — Linter; 10.0 removes eslintrc. · area: build-tooling
- [Bun](https://bun.sh/blog/bun-v1.3.9) — Runtime; 1.3.9 adds parallel script running. · area: runtime
- [almostnode](https://almostnode.dev/) — Experimental Node runtime in the browser. · area: runtime
- [@huggingface/transformers](https://huggingface.co/blog/transformersjs-v4) — Transformers.js; v4 preview on WebGPU. · area: ai-llm
- [ink](https://github.com/vadimdemedes/ink/releases/tag/v6.7.0) — React terminal UIs; 6.7 adds concurrent rendering. · area: cli-terminal
- [@vinejs/vine](https://github.com/vinejs/vine/releases/tag/v4.3.0) — Validation library; 4.3 exports JSON Schema. · area: data-validation
- [Shovel.js](https://shovel.js.org/blog/introducing-shovel/) — Service Worker-style full-stack framework. · area: web-frameworks
- [docx](https://github.com/dolanmiu/docx/releases/tag/9.5.2) — Word document generation; 9.5.2 released. · area: utilities
- [prisma](https://github.com/prisma/prisma/releases/tag/7.4.0) — ORM; 7.4.0 adds caching and partial indexes. · area: databases-orms
- [aedes](https://github.com/moscajs/aedes) — MQTT broker; 1.0 released. · area: messaging-queues
- [awilix](https://github.com/jeffijoe/awilix) — IoC container; 12.1 released. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v10.29.3) — Package manager; 10.29.3 released. · area: build-tooling
- [orange-orm](https://github.com/alfateam/orange-orm/releases/tag/v5.0.0) — ORM; 5.0 released. · area: databases-orms
- [broz](https://github.com/antfu/broz) — Website screenshot tool. · area: cli-terminal
- [shiki](https://shiki.style/) — Syntax highlighter. · area: frontend-ui
- [Promethee](https://codeberg.org/smnx/promethee) — UEFI bindings for JavaScript. · area: runtime
- [Duktape](https://github.com/svaarala/duktape) — Embeddable JavaScript engine. · area: runtime
- [webpack](https://webpack.js.org/blog/2026-04-02-roadmap-2026/) — Bundler; 2026 roadmap published. · area: build-tooling

## Worth learning next

- Explicit resource management (`using`, `await using`) for database connections and file handles in services.
- Robust outbound HTTP in Node: timeouts, retries with backoff and Undici connection pools.
- ESLint 10 flat config in a monorepo.

## Source

- Issue on the web: https://nodeweekly.com/issues/611
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c532907320125b)
