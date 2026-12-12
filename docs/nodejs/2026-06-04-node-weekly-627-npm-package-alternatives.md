---
title: "Node Weekly #627: Find better alternatives to npm packages"
source: "Node Weekly"
date: 2026-06-04
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, nodejs-releases, redis, typescript]
link: "https://nodeweekly.com/issues/627"
gmail_thread: "19e93af8ae26e0e3"
---

## Summary

The e18e project's replacements.fyi suggests lighter packages or built-in Node APIs for common dependencies, and a companion article gives a checklist for judging an npm package before installing it. Node 26.3 raises the default `Buffer.poolSize` and adds `permission.drop()`, more npm supply-chain attacks hit Red Hat packages and node-gyp, and VoidZero joins Cloudflare. Tools include the GA Copilot SDK, node-redis 6.0 with RESP3 by default, Hocuspocus 4 and Structon.

## Key takeaways

- replacements.fyi maps a package name to lighter alternatives or native APIs with code snippets (for example `axios` to `fetch`).
- Node 26.3 raises the default `Buffer.poolSize` to 64 KB, adds `permission.drop()` to the permission model and stops guaranteeing macOS Universal binaries.
- Red Hat npm packages were hit by the Miasma attack and a self-propagating worm hid in `binding.gyp` files; vet install scripts and provenance before adding dependencies.
- Express's multiparty 4.3.0 fixes three denial-of-service bugs.
- node-redis 6.0 ships with Redis 8.8, uses RESP3 by default and has a v5-to-v6 migration guide.
- RepoFlow's benchmarks found little performance difference between Node 24, 25 and 26 in all but one test.

## Links

### Featured

- [replacements.fyi](https://replacements.fyi/) — e18e's tool that suggests lighter alternatives or Node APIs for an npm package, with code snippets. (summary from the issue)
- [Node.js 26.3.0 (Current) Released](https://nodejs.org/en/blog/release/v26.3.0) — Raises the default `Buffer.poolSize` to 64 KB, adds `permission.drop()` and ends the guarantee of macOS Universal binaries. (summary from the issue)
- [Commit: raise Buffer.poolSize](https://github.com/nodejs/node/commit/a2a4b33dd8) — The commit that changes the default buffer pool size. (summary from the issue)
- [permission.drop() docs](https://nodejs.org/api/permissions.html#permissiondropscope-reference) — API reference for dropping a granted permission at runtime. (summary from the issue)
- [Permissions model docs](https://nodejs.org/api/permissions.html) — Overview of Node's permission model. (summary from the issue)

### In brief

- [Miasma supply chain attack targeting Red Hat npm packages](https://www.wiz.io/blog/miasma-supply-chain-attack-targeting-redhat-npm-packages) — Wiz reports numerous Red Hat npm packages being targeted. (summary from the issue)
- [node-gyp supply chain compromise](https://snyk.io/blog/node-gyp-supply-chain-compromise-self-propagating-npm-worm-binding-gyp/) — Snyk describes a self-propagating npm worm hidden in `binding.gyp` files. (summary from the issue)
- [Node.js Interactive at RenderATL 2026](https://openjsf.org/blog/nodejs-interactive-at-renderatl26) — The OpenJS event returns alongside RenderATL in Atlanta on August 12-13. (summary from the issue)
- [RenderATL](https://www.renderatl.com/) — The host conference's site. (summary from the issue)
- [VoidZero joins Cloudflare](https://blog.cloudflare.com/voidzero-joins-cloudflare/) — The company behind Vite, Vitest, Rolldown, Oxc and Vite+ joins Cloudflare. (summary from the issue)
- [VoidZero](https://voidzero.dev/) — VoidZero's own site. (summary from the issue)
- [Express security releases: multiparty 4.3.0](https://expressjs.com/en/blog/2026-05-31-security-releases/) — The Express team fixes three denial-of-service vulnerabilities in multiparty. (summary from the issue)

### Articles

- [How to Evaluate an npm Package (2026 Edition)](https://blog.gaborkoos.com/posts/2026-05-29-How-to-Evaluate-an-npm-Package-2026-Edition/) — Gabor Koos's checklist of red flags to check before installing a package: provenance, install scripts, CI quality and more. (summary from the issue)
- [How Wasmer Used Codex to Build a Node.js Runtime](https://openai.com/index/wasmer/) — OpenAI case study on Wasmer using Codex to run Node workloads in a WebAssembly sandbox, producing Edge.js. (summary from the issue)
- [Wasmer](https://wasmer.io/) — The WebAssembly runtime company's site. (summary from the issue)
- [Edge.js: safe Node.js using a Wasm sandbox](https://wasmer.io/posts/edgejs-safe-nodejs-using-wasm-sandbox) — Wasmer's announcement of the open-source Edge.js project. (summary from the issue)
- [Benchmarking Node.js 24 vs 25 vs 26](https://www.repoflow.io/blog/node-js-24-vs-25-vs-26-complete-benchmark) — RepoFlow finds little difference between recent releases except in one case. (summary from the issue)
- [Node.js 16 to 25 benchmarks](https://www.repoflow.io/blog/node-js-16-to-25-benchmarks-how-performance-evolved-over-time) — RepoFlow's earlier look at performance across many Node versions. (summary from the issue)
- [TypeScript Tips Everyone Should Know](https://github.com/AllThingsSmitty/typescript-tips-everyone-should-know) — Matt Smith's concise checklist for safer, cleaner everyday TypeScript. (summary from the issue)

### Code and tools

- [GitHub Copilot SDK now generally available](https://github.blog/changelog/2026-06-02-copilot-sdk-is-now-generally-available/) — The SDK exposes Copilot's agent engine to your own apps, including Node, with custom tools and an existing Copilot subscription. (summary from the issue)
- [Copilot SDK getting started](https://docs.github.com/en/copilot/how-tos/copilot-sdk/getting-started) — GitHub's setup guide for the SDK. (summary from the issue)
- [Copilot SDK cookbook](https://github.com/github/awesome-copilot/tree/main/cookbook/copilot-sdk) — Example recipes for the SDK. (summary from the issue)
- [zod-hoist](https://github.com/gajus/babel-plugin-zod-hoist) — Gajus Kuizinas's Babel plugin that hoists Zod schema definitions so validation runs much faster. (summary from the issue)
- [Slonik](https://github.com/gajus/slonik) — The same author's Postgres client, mentioned for context. (summary from the issue)
- [node-redis 6.0 release](https://github.com/redis/node-redis/releases/tag/redis%406.0.0) — The official Redis driver adds new array commands and uses RESP3 by default. (summary from the issue)
- [Announcing Redis 8.8](https://redis.io/blog/announcing-redis-8-8/) — The Redis release node-redis 6.0 ships alongside. (summary from the issue)
- [node-redis v5 to v6 migration guide](https://github.com/redis/node-redis/blob/redis@6.0.0/docs/v5-to-v6.md) — Steps for upgrading from 5.x. (summary from the issue)
- [Introducing Structon](https://www.harper.fast/resources/introducing-structon-random-access-binary-encoding-for-javas) — Kris Zyp's binary format that reads single fields straight from a buffer without deserialising whole records. (summary from the issue)
- [Hocuspocus 4](https://tiptap.dev/docs/hocuspocus/getting-started/overview) — Tiptap's Yjs-based real-time collaboration backend for Node, Bun, Deno or Cloudflare Workers. (summary from the issue)
- [Yjs](https://yjs.dev/) — The CRDT library Hocuspocus builds on. (summary from the issue)
- [Axios 1.17](https://github.com/axios/axios) — The HTTP client adds zstd decompression on Node. (summary from the issue)
- [pnpm 11.5](https://pnpm.io/blog/releases/11.5) — pnpm now recognises staged npm publishes in its trust checks. (summary from the issue)
- [pnpm 11.5 recognises npm staged publishes](https://socket.dev/blog/pnpm-11-5-adds-support-for-recognizing-npm-staged-publishes) — Socket's write-up of the change. (summary from the issue)
- [Launching node-oracledb 7.0](https://medium.com/@sharad-chandran/launching-node-oracledb-7-0-aad650374909) — Release post for the official Oracle Database driver. (summary from the issue)
- [node-libcurl 5.1](https://github.com/JCMais/node-libcurl) — libcurl bindings for Node. (summary from the issue)

## Packages and tools

- [replacements.fyi](https://replacements.fyi/) — e18e tool suggesting lighter alternatives or native APIs for npm packages. · area: utilities
- [Node.js](https://nodejs.org/) — Runtime; 26.3 raises Buffer.poolSize to 64 KB and adds permission.drop(). · area: runtime
- [multiparty](https://www.npmjs.com/package/multiparty) — Multipart form parser; 4.3.0 fixes three DoS bugs. · area: web-frameworks
- [node-gyp](https://www.npmjs.com/package/node-gyp) — Native addon build tool whose binding.gyp files were abused by a worm. · area: build-tooling
- [Vite](https://www.npmjs.com/package/vite) — Build tool from VoidZero, now part of Cloudflare. · area: build-tooling
- [Edge.js](https://wasmer.io/posts/edgejs-safe-nodejs-using-wasm-sandbox) — Wasmer's Node-compatible runtime in a WebAssembly sandbox. · area: runtime
- [Wasmer](https://wasmer.io/) — WebAssembly runtime and platform. · area: runtime
- [Copilot SDK](https://docs.github.com/en/copilot/how-tos/copilot-sdk/getting-started) — Embeds GitHub Copilot's agent engine in your apps; now GA. · area: ai-llm
- [babel-plugin-zod-hoist](https://github.com/gajus/babel-plugin-zod-hoist) — Babel plugin that hoists Zod schemas for faster validation. · area: build-tooling
- [zod](https://www.npmjs.com/package/zod) — Schema validation library targeted by zod-hoist. · area: data-validation
- [slonik](https://github.com/gajus/slonik) — Postgres client for Node. · area: databases-orms
- [redis](https://github.com/redis/node-redis) — Official Node Redis driver; 6.0 defaults to RESP3 and adds array commands. · area: databases-orms
- [Structon](https://www.harper.fast/resources/introducing-structon-random-access-binary-encoding-for-javas) — Random-access binary encoding for JavaScript objects. · area: utilities
- [Hocuspocus](https://tiptap.dev/docs/hocuspocus/getting-started/overview) — Yjs real-time collaboration backend; v4 released. · area: http-networking
- [yjs](https://yjs.dev/) — CRDT library for shared editing. · area: utilities
- [axios](https://github.com/axios/axios) — HTTP client; 1.17 adds zstd decompression on Node. · area: http-networking
- [pnpm](https://pnpm.io/) — Package manager; 11.5 recognises npm staged publishes. · area: build-tooling
- [oracledb](https://www.npmjs.com/package/oracledb) — Official Oracle Database driver; 7.0 released. · area: databases-orms
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings for Node; 5.1 released. · area: http-networking

## Worth learning next

- A package-vetting checklist (provenance, install scripts, maintainers) for adding dependencies at work.
- Node's permission model, including `permission.drop()` for shedding access after startup.
- RESP3 and what changes when upgrading node-redis from 5.x to 6.0.

## Source

- Issue on the web: https://nodeweekly.com/issues/627
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e93af8ae26e0e3)
