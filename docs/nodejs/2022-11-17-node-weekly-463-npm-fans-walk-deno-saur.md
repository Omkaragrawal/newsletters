---
title: "Node Weekly #463: Now npm fans can walk the Deno-saur"
source: "Node Weekly"
date: 2022-11-17
topic: nodejs
tags: [node-weekly, deno, nodejs-releases, npm-scripts, webassembly]
link: "https://nodeweekly.com/issues/463"
gmail_thread: "18486d70ebde2ad0"
---

## Summary

Deno 1.28 makes npm package support stable, without node_modules, package.json or an install step. Google's Wireit adds parallelism, dependencies and caching to npm scripts, and Node 19.1.0 brings mocking to `node:test`, recursive `fs.watch` on Linux and drops the fetch experimental warning. The issue also covers WebAssembly for Node developers, TypeScript 4.9's event-based file watching, Nuxt 3.0 and a typed gRPC client generator.

## Key takeaways

- Deno 1.28 can import npm packages directly via `npm:` specifiers, with no package.json or node_modules.
- Wireit wraps npm, pnpm and yarn scripts with parallel runs, dependency cascades and result caching.
- Node 19.1.0 adds mocking to the built-in test runner, recursive `fs.watch` on Linux and makes fetch quieter by removing its experimental warning.
- TypeScript 4.9 watches files with file system events instead of polling, which is cheaper.
- Nuxt 3.0 is a rewrite on Vite, Vue 3 and Nitro, supporting Node 14 to 19.
- Faster UTF-8 decoding was on its way into Node core.

## Links

### Top stories

- [Deno 1.28 Released](https://deno.com/blog/v1.28) — Makes npm module support stable, with no node_modules, package.json or npm install needed. (summary from the issue)
- [Wes Bos on Deno npm support](https://www.youtube.com/watch?v=X2qxpDriWjY) — A six-minute screencast demonstrating the feature. (summary from the issue)
- [Wireit](https://github.com/google/wireit) — Google's tool that upgrades npm, pnpm and yarn scripts with parallelism, cascades and caching. (summary from the issue)
- [zx](https://github.com/google/zx) — Another Google Node tool, for writing scripts in JavaScript. (summary from the issue)
- [Node v19.1.0 (Current) Released](https://nodejs.org/en/blog/release/v19.1.0/) — Adds mocking to `node:test`, recursive `fs.watch` on Linux and drops the fetch experimental warning. (summary from the issue)
- [Augmenting Node.js with WebAssembly](https://www.youtube.com/watch?v=bYCrCKNJBW8) — A 15-minute NodeConf EU 2022 talk introducing WebAssembly for Node developers, with a basic demo. (summary from the issue)

### In brief

- [Announcing TypeScript 4.9](https://devblogs.microsoft.com/typescript/announcing-typescript-4-9/) — The release now watches files with file system events instead of frequent polling. (summary from the issue)
- [GitHub Codespaces](https://github.com/features/codespaces) — GitHub's online dev environment, now open to more users. (summary from the issue)
- [Node.js in Codespaces crash course](https://www.youtube.com/watch?v=D_5T6KMTRb8) — A 40-minute video building a simple Node app in Codespaces. (summary from the issue)
- [Faster UTF-8 decoding in Node](https://twitter.com/yagiznizipli/status/1590791408171945984) — A post indicating significantly faster UTF-8 decoding is coming to Node. (summary from the issue)

### Code and tools

- [Nuxt 3.0](https://nuxt.com/v3) — The Vue-based framework's rewrite on Vite, Vue 3 and Nitro, with first-class TypeScript and support for Node 14 to 19. (summary from the issue)
- [node-libcurl 3.0](https://github.com/JCMais/node-libcurl) — Node bindings for libcurl. (summary from the issue)
- [libcurl](https://curl.haxx.se/libcurl/) — The established multi-protocol transfer library being wrapped. (summary from the issue)
- [ProtoClient](https://github.com/codenothing/proto-client) — Generates typed gRPC client code from `.proto` files. (summary from the issue)
- [Hadmean](https://hadmean.com/) — A pre-release no-code admin app generator built on Next.js. (summary from the issue)
- [Hadmean demo](https://demo.hadmean.com/) — A live demo of the generated admin app. (summary from the issue)
- [BurstValve](https://github.com/codenothing/burst-valve) — An in-memory queue that coalesces concurrent async calls to cut load and raise throughput. (summary from the issue)

### Releases

- [TestCafe 2.1](https://github.com/DevExpress/testcafe/releases/tag/v2.1.0) — Automated end-to-end web testing. (summary from the issue)
- [Needle 3.2](https://github.com/tomas/needle) — A streamable HTTP client. (summary from the issue)
- [Happy DOM 7.7](https://github.com/capricorn86/happy-dom) — A JavaScript browser implementation without a GUI. (summary from the issue)
- [node-ble 1.9](https://github.com/chrvadala/node-ble) — Bluetooth Low Energy for Node over D-Bus. (summary from the issue)
- [DOCX 7.7](https://github.com/dolanmiu/docx) — Generates Word files through a declarative API. (summary from the issue)
- [Restify 9.0](https://github.com/restify/node-restify) — A REST API framework. (summary from the issue)
- [Fastify 4.10](https://github.com/fastify/fastify/releases/tag/v4.10.0) — Low-overhead web framework. (summary from the issue)
- [npkill 0.10](https://github.com/voidcosmos/npkill) — Cleans up node_modules directories. (summary from the issue)
- [cron-parser 4.7](https://github.com/harrisiirak/cron-parser) — Parses cron expressions. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/blog/v1.28) — JavaScript runtime; 1.28 makes npm support stable. · area: runtime
- [wireit](https://github.com/google/wireit) — Smarter npm scripts with caching and parallelism. · area: build-tooling
- [zx](https://github.com/google/zx) — JavaScript shell scripting tool. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; 19.1.0 adds test mocking and recursive fs.watch on Linux. · area: runtime
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-4-9/) — 4.9 uses event-based file watching. · area: build-tooling
- [GitHub Codespaces](https://github.com/features/codespaces) — Cloud development environments. · area: devops-infra
- [nuxt](https://nuxt.com/v3) — Vue meta-framework; 3.0 rewritten on Vite, Vue 3 and Nitro. · area: web-frameworks
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings; 3.0 released. · area: http-networking
- [proto-client](https://github.com/codenothing/proto-client) — Typed gRPC client generator. · area: http-networking
- [Hadmean](https://hadmean.com/) — No-code admin app generator. · area: frontend-ui
- [burst-valve](https://github.com/codenothing/burst-valve) — In-memory queue for high-concurrency async calls. · area: utilities
- [testcafe](https://github.com/DevExpress/testcafe) — End-to-end testing; 2.1 released. · area: testing
- [needle](https://github.com/tomas/needle) — Streaming HTTP client; 3.2 released. · area: http-networking
- [happy-dom](https://github.com/capricorn86/happy-dom) — Headless DOM; 7.7 released. · area: testing
- [node-ble](https://github.com/chrvadala/node-ble) — Bluetooth Low Energy via D-Bus; 1.9 released. · area: utilities
- [docx](https://github.com/dolanmiu/docx) — Word document generation; 7.7 released. · area: utilities
- [restify](https://github.com/restify/node-restify) — REST framework; 9.0 released. · area: web-frameworks
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.10 released. · area: web-frameworks
- [npkill](https://github.com/voidcosmos/npkill) — node_modules cleanup; 0.10 released. · area: cli-terminal
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron parser; 4.7 released. · area: utilities

## Worth learning next

- Mocking with `node:test` as a replacement for Jest in small services.
- Caching and dependency graphs for npm scripts in a monorepo (Wireit, Nx, Turborepo).

## Source

- Issue on the web: https://nodeweekly.com/issues/463
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18486d70ebde2ad0)
