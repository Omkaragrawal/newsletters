---
title: "Node Weekly #613: AdonisJS v7 brings batteries-included framework upgrades"
source: "Node Weekly"
date: 2026-02-26
topic: nodejs
tags: [node-weekly, adonisjs, web-frameworks, nodejs-releases, security, structured-concurrency]
link: "https://nodeweekly.com/issues/613"
gmail_thread: "19c9b238f6dddfc0"
---

## Summary

AdonisJS v7 leads the issue, adding OpenTelemetry integration, new starter kits, barrel file generation and end-to-end type safety to the batteries-included framework. Node 25.7 moves `node:sqlite` to release candidate, a native `node:logger` module is progressing, and the project tightened HackerOne report requirements. Articles cover path traversal defence, the Vercel AI SDK, git's "magic" files, structured concurrency and npm trusted publishing from GitHub Actions; elsewhere, the React Foundation launched and Deno 2.7 made Temporal stable.

## Key takeaways

- AdonisJS v7 bundles auth, ORM, queues and testing, and now adds OpenTelemetry, new starter kits and end-to-end type safety; a v6-to-v7 upgrade guide is available.
- `node:sqlite` reached release candidate in Node 25.7, a step towards a stable built-in SQLite driver.
- A native logger module is being built for Node core.
- Node now rejects HackerOne reports from new researchers without enough signal, to cut low-quality submissions.
- For path traversal, resolve the requested path and verify it stays inside the intended base directory before touching the file system.
- npm's OIDC trusted publishing lets GitHub Actions publish without long-lived tokens.
- React is no longer owned by Meta: the React Foundation now holds React and related projects.

## Links

### Featured

- [AdonisJS v7 Released](https://adonisjs.com/blog/v7) — The batteries-included Node framework adds a new site, OpenTelemetry, new starter kits, barrel file generation and end-to-end type safety. (summary from the issue)
- [AdonisJS v6 to v7 upgrade guide](https://docs.adonisjs.com/v6-to-v7) — Steps for existing Adonis apps to upgrade. (summary from the issue)

### In brief

- [Node.js v25.7.0 (Current)](https://nodejs.org/en/blog/release/v25.7.0) — Current release in which `node:sqlite` reaches release candidate. (summary from the issue)
- [node:sqlite docs](https://nodejs.org/docs/latest/api/sqlite.html) — Documentation for the built-in SQLite module. (summary from the issue)
- [Node.js v24.14.0 (LTS)](https://nodejs.org/en/blog/release/v24.14.0) — LTS release. (summary from the issue)
- [PR: node:logger](https://github.com/nodejs/node/pull/60468) — Ongoing work to add a native logger module to Node core. (summary from the issue)
- [Draft node:logger docs](https://github.com/mertcanaltin/node/blob/d8334dcea284140ddef703001676d82b21a71a15/doc/api/logger.md) — Rough in-progress documentation for the logger API. (summary from the issue)
- [HackerOne signal requirement](https://nodejs.org/en/blog/announcements/hackerone-signal-requirement) — Node raises the HackerOne signal threshold and rejects reports from new researchers without signal. (summary from the issue)

### Articles

- [How to Prevent Path Traversal Attacks in Node](https://nodejsdesignpatterns.com/blog/nodejs-path-traversal-security/) — Luciano Mammino walks through an attack scenario and its mitigations, with a short summary of the essentials. (summary from the issue)
- [Getting Started with the Vercel AI SDK in Node](https://thecodebarbarian.com/getting-started-with-the-vercel-ai-sdk-in-nodejs.html) — Valeri Karpov shows how the AI SDK abstracts over multiple model providers. (summary from the issue)
- [Git's Magic Files](https://nesbitt.io/2026/02/05/git-magic-files.html) — Andrew Nesbitt covers the files that shape git behaviour, from ignores to language detection and commit templates. (summary from the issue)
- [Why JavaScript Needs Structured Concurrency](https://frontside.com/effection/blog/2026-02-06-structured-concurrency-for-javascript/) — Taras Mankovski argues for structured concurrency and shows it with Effection. (summary from the issue)
- [How to Publish to npm from GitHub Actions](https://glebbahmutov.com/blog/npm-publish-from-github/) — Gleb Bahmutov uses npm's OIDC trusted publishing to publish from CI. (summary from the issue)

### Code and tools

- [numpy-ts](https://numpyts.dev/) — A NumPy-style library for TypeScript at about 94% API coverage. (summary from the issue)
- [numpy-ts playground](https://numpyts.dev/v1.0.x/playground) — Online playground for trying the library. (summary from the issue)
- [Edge: A JS-Like Template Engine for Node](https://edgejs.dev/docs/introduction) — Template engine that uses JavaScript syntax for view logic instead of a new language. (summary from the issue)
- [bignumber.js 10.0](https://mikemcl.github.io/bignumber.js/) — Arbitrary-precision decimal arithmetic beyond the limits of `Number` and `BigInt`. (summary from the issue)
- [Emscripten 5.0.2](https://github.com/emscripten-core/emscripten/blob/main/ChangeLog.md#502---022526) — LLVM-to-WebAssembly compiler release that removes Node workarounds no longer needed. (summary from the issue)
- [Hono 4.12](https://github.com/honojs/hono/releases/tag/v4.12.0) — Release of the Web Standards-based multi-runtime framework. (summary from the issue)
- [BullMQ v5.70](https://github.com/taskforcesh/bullmq) — Redis-based distributed job queue for Node. (summary from the issue)
- [Orange ORM 5.2](https://github.com/alfateam/orange-orm/releases/tag/v5.2.0) — Release of the Orange ORM. (summary from the issue)
- [Basic FTP 5.2](https://github.com/patrickjuchli/basic-ftp) — Simple FTP client release. (summary from the issue)
- [ESLint 10.0.2](https://eslint.org/blog/2026/02/eslint-v10.0.2-released/) — Patch release of ESLint 10. (summary from the issue)

### Elsewhere in the ecosystem

- [Deno 2.7](https://deno.com/blog/v2.7) — Stable Temporal, Windows on ARM, `overrides` in `package.json` and better Node compatibility. (summary from the issue)
- [NanoVM](https://github.com/userland-run/nano) — Experimental RISC-V Linux userland emulator that runs Node and npm in the browser. (summary from the issue)
- [Canvas compression trick](https://jstrieb.github.io/posts/canvas-compress/) — Compressing text from JavaScript by going through the browser's canvas element. (summary from the issue)
- [The React Foundation](https://react.dev/blog/2026/02/24/the-react-foundation) — React and related projects move from Meta to a new foundation. (summary from the issue)
- [TypeScript 5.x to 6.0 migration notes](https://gist.github.com/privatenumber/3d2e80da28f84ee30b77d53e1693378f) — Detailed migration notes meant to be handed to an AI agent. (summary from the issue)
- [Farewell Rust](https://yieldcode.blog/post/farewell-rust/) — A developer explains moving a project from Rust to Node. (summary from the issue)

## Packages and tools

- [AdonisJS](https://adonisjs.com/blog/v7) — Batteries-included framework; v7 adds OpenTelemetry and end-to-end types. · area: web-frameworks
- [Node.js](https://nodejs.org/en/blog/release/v25.7.0) — Runtime; 25.7 moves `node:sqlite` to RC and 24.14.0 LTS released. · area: runtime
- [Vercel AI SDK](https://www.npmjs.com/package/ai) — Provider-agnostic toolkit for LLM apps. · area: ai-llm
- [effection](https://frontside.com/effection/blog/2026-02-06-structured-concurrency-for-javascript/) — Structured concurrency library for JavaScript. · area: utilities
- [numpy-ts](https://numpyts.dev/) — NumPy-like numerical library for TypeScript. · area: utilities
- [edge.js](https://edgejs.dev/docs/introduction) — JavaScript-syntax template engine. · area: web-frameworks
- [bignumber.js](https://mikemcl.github.io/bignumber.js/) — Arbitrary-precision arithmetic; 10.0 released. · area: utilities
- [Emscripten](https://github.com/emscripten-core/emscripten/blob/main/ChangeLog.md#502---022526) — LLVM to WebAssembly compiler; 5.0.2 removes old Node hacks. · area: build-tooling
- [hono](https://github.com/honojs/hono/releases/tag/v4.12.0) — Web framework; 4.12 released. · area: web-frameworks
- [bullmq](https://github.com/taskforcesh/bullmq) — Redis-based job queue; 5.70 released. · area: messaging-queues
- [orange-orm](https://github.com/alfateam/orange-orm/releases/tag/v5.2.0) — ORM; 5.2 released. · area: databases-orms
- [basic-ftp](https://github.com/patrickjuchli/basic-ftp) — FTP client; 5.2 released. · area: http-networking
- [eslint](https://eslint.org/blog/2026/02/eslint-v10.0.2-released/) — Linter; 10.0.2 released. · area: build-tooling
- [Deno](https://deno.com/blog/v2.7) — Runtime; 2.7 makes Temporal stable. · area: runtime
- [NanoVM](https://github.com/userland-run/nano) — RISC-V Linux emulator running Node in the browser. · area: runtime

## Worth learning next

- Path traversal and other file-handling vulnerabilities in upload and download endpoints.
- BullMQ job design (retries, idempotency, rate limits) for background processing in Node.
- Arbitrary-precision decimals (bignumber.js) for money and rate calculations.

## Source

- Issue on the web: https://nodeweekly.com/issues/613
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c9b238f6dddfc0)
