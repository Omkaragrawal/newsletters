---
title: "JavaScript Weekly #770: What's next for JavaScript frameworks in 2026"
source: "JavaScript Weekly"
date: 2026-01-28
topic: nodejs
tags: [javascript, nodejs-releases, bun, bundlers, typescript, claude-code]
link: "https://javascriptweekly.com/issues/770"
gmail_thread: "19c0159af206aaf2"
---

## Summary

Issue #770 leads with LibPDF, a modern TypeScript library for parsing, editing, signing and generating PDFs, and Ryan Carniato's yearly review of where JS frameworks are heading. Releases include Node.js 25.5.0 (a `--build-sea` flag for single executable apps), Bun 1.3.7 (faster async/await, JSON5 and JSONL parsing), the Rolldown 1.0 release candidate and npm 11.8.0. Articles cover porting 100K lines of TypeScript to Rust with Claude Code in a month, building a small embeddable JS runtime, Turbopack's incremental computation, a six-year-old memory leak in a Cloud Function, serverless cold starts across Vercel, Netlify and Cloudflare, and an argument that SPAs are a performance dead end. The ecosystem section links OpenAI's write-up of the Codex agent loop.

## Key takeaways

- Node.js 25.5.0 adds `--build-sea`, which builds a single executable application in one step instead of the manual blob-generation and injection steps.
- Bun 1.3.7 picks up a JavaScriptCore update that makes async/await about 35% faster, improves ARM64 performance, adds native JSON5 and JSONL parsing, and can write profiling output as Markdown.
- Porting a large codebase with a coding agent works but needs engineering judgement and constant supervision; the 100K-line Pokémon Showdown port to Rust needed techniques to keep Claude Code from bogging down on a task that size.
- Rolldown 1.0 RC is a Rust bundler with a Rollup-compatible API and esbuild feature parity; it is the bundler behind Vite's move away from esbuild plus Rollup.
- Leaks in warm, reused serverless instances can go unnoticed for years (DebugBear's Cloud Function leak was six years old), so watch memory across invocations, not just per request.
- Two accessor proposals (Composable Accessors and Alias Accessors) reached TC39 stage 1.

## Links

- [Introducing LibPDF: the PDF library TypeScript deserves](https://documenso.com/blog/introducing-libpdf-the-pdf-library-typescript-deserves) — Documenso's library for parsing, modifying, signing and generating PDFs in Node, Bun and the browser with a modern API. (not read: fetch limit)
- [JavaScript frameworks: heading into 2026](https://dev.to/this-is-learning/javascript-frameworks-heading-into-2026-2hel) — SolidJS creator Ryan Carniato's annual review of four areas where frameworks are evolving. (not read: fetch limit)

### In brief

- [Composable Accessors proposal](https://github.com/tc39/proposal-composable-accessors) — Stage 1 TC39 proposal from Lea Verou for reusable accessor behaviour. (not read: fetch limit)
- [Alias Accessors proposal](https://github.com/tc39/proposal-alias-accessors) — Stage 1 TC39 proposal for declaring a property as an alias of another. (not read: fetch limit)
- [Rob Palmer's TC39 plenary update](https://bsky.app/profile/robpalmer.bsky.social/post/3mcz334l4ck27) — Summary of other proposal movement at the latest TC39 meeting. (not read: failed)
- [Three.js Quake](https://mrdoob.github.io/three-quake/) — Three.js creator's browser port of 1996's Quake; [source](https://github.com/mrdoob/three-quake). (not read: fetch limit)
- [mrdoob's thread on the Quake port](https://x.com/mrdoob/status/2015076521531355583) — Background on how the port was made. (not read: failed)
- [JSBenchmarks.com](https://jsbenchmarks.com/) — New benchmark comparing popular frameworks with open example apps ([repo](https://github.com/jsbenchmarks/jsbenchmarks)); read results critically. (not read: fetch limit)

### Releases

- [Node.js 25.5.0 (Current)](https://nodejs.org/en/blog/release/v25.5.0) — Adds `--build-sea` to simplify building single executable applications. (not read: fetch limit)
- [Bun v1.3.7](https://bun.com/blog/bun-v1.3.7) — JavaScriptCore update with about 35% faster async/await, ARM64 gains, Markdown profiling output, and native JSON5 and JSONL parsing. (not read: fetch limit)
- [Announcing Rolldown 1.0 RC](https://voidzero.dev/posts/announcing-rolldown-rc) — Release candidate of the Rust-based, Rollup-compatible bundler with esbuild feature parity. (not read: fetch limit)
- [npm v11.8.0](https://github.com/npm/cli/releases/tag/v11.8.0) — New npm CLI minor release. (not read: fetch limit)
- [Emscripten 5.0 changelog](https://github.com/emscripten-core/emscripten/blob/main/ChangeLog.md#500---012426) — Major release of the C/C++-to-WebAssembly toolchain. (not read: fetch limit)
- [Neutralinojs 6.5.0 release notes](https://neutralino.js.org/docs/release-notes/framework/#v650) — Lightweight desktop app framework update. (not read: fetch limit)

### Articles and videos

- [Porting 100K lines from TypeScript to Rust using Claude Code in a month](https://blog.vjeux.com/2026/analysis/porting-100k-lines-from-typescript-to-rust-using-claude-code-in-a-month.html) — Christopher Chedeau ports the [Pokémon Showdown](https://github.com/smogon/pokemon-showdown) battle simulator to Rust and shares workarounds for an agent struggling with a task this large; agents are great but need expertise and babysitting. (not read: fetch limit)
- [Building a JavaScript runtime in one month](https://themackabu.dev/blog/js-in-one-month) — Building Ant, a JS engine small enough to embed in a C program but complete enough to run real code ([repo](https://github.com/themackabu/ant/)). (not read: fetch limit)
- [Inside Turbopack: building faster by building less](https://nextjs.org/blog/turbopack-incremental-computation) — How incremental computation gives Turbopack faster hot reloads, better scaling and persistent caching on large codebases. (not read: fetch limit)
- [Bun explained in 100 seconds](https://www.youtube.com/watch?v=M4TufsFlv_o) — Fireship's quick overview of Bun. (not read: failed)
- [Fixing a 6-year-old JavaScript memory leak in a Google Cloud Function](https://www.debugbear.com/blog/javascript-memory-leak) — DebugBear's hunt for a long-lived leak in a serverless function. (not read: fetch limit)
- [Build a dinosaur runner game with Deno, part 4](https://deno.com/blog/build-a-game-with-deno-4) — Fourth part of the Deno blog's game tutorial series. (not read: fetch limit)
- [Vercel vs Netlify vs Cloudflare: serverless cold starts compared](https://punits.dev/blog/vercel-netlify-cloudflare-serverless-cold-starts/) — Measured cold-start comparison across three serverless platforms. (not read: fetch limit)
- [SPAs are a performance dead end](https://www.yegor256.com/2026/01/25/spa-vs-performance.html) — Argument that single-page apps can't match server-rendered pages on performance. (not read: fetch limit)

### Code and tools

- [Midscene.js](https://midscenejs.com/) — ByteDance's tool for driving web, mobile (including [iOS](https://midscenejs.com/ios-getting-started.html)) and desktop UIs from JavaScript plus natural language using vision models. (not read: fetch limit)
- [Travels 1.0](https://github.com/mutativejs/travels) — Framework-agnostic undo/redo library that stores changes (patches) instead of full snapshots to save memory. (not read: fetch limit)
- [SonicJS 2.7](https://sonicjs.com/) — Edge-native headless CMS for Cloudflare Workers ([repo](https://github.com/lane711/sonicjs)). (not read: fetch limit)
- [Announcing Mastra 1.0](https://mastra.ai/blog/announcing-mastra-1) — First stable release of the TypeScript framework for AI apps and agents from the former Gatsby team. (not read: fetch limit)
- [Billboard.js 3.18.0](https://netil.medium.com/billboard-js-3-18-0-arc-annotations-per-group-normalization-enhanced-treemap-labels-03518c25af76) — D3-based chart library release with arc annotations, per-group normalisation and better treemap labels. (not read: fetch limit)

### Elsewhere in the ecosystem

- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/) — OpenAI's technical walkthrough of how its Codex coding agent loop works; useful if you build your own agent. (not read: fetch limit)
- [Super Monkey Ball on the web](https://monkeyball-online.pages.dev/) — Browser port with surprisingly few dependencies ([source](https://github.com/sndrec/WebMonkeyBall/tree/main)). (not read: fetch limit)
- [Mystral Native.js](https://github.com/mystralengine/mystralnative) — Experimental runtime for running JS games natively on WebGPU, "Electron for games" without Chromium. (not read: fetch limit)
- [Telnet places](https://telnet.org/htm/places.htm) — List of text-based services still reachable over telnet. (not read: fetch limit)
- [How to favicon: three files that fit most needs](https://evilmartians.com/chronicles/how-to-favicon-in-2021-six-files-that-fit-most-needs) — Evil Martians' updated guide to a minimal favicon setup. (not read: fetch limit)

## Packages and tools

- [LibPDF](https://github.com/libpdf-js/core) — TypeScript PDF parsing, editing, signing and generation for Node, Bun and browsers. · area: utilities
- [bun](https://github.com/oven-sh/bun) — JavaScript runtime; 1.3.7 brings faster async/await and JSON5/JSONL parsing. · area: runtime
- [rolldown](https://www.npmjs.com/package/rolldown) — Rust bundler with a Rollup-compatible API; 1.0 RC. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — npm CLI; v11.8.0. · area: build-tooling
- [Emscripten](https://github.com/emscripten-core/emscripten) — C/C++ to WebAssembly compiler toolchain; 5.0. · area: build-tooling
- [Neutralinojs](https://github.com/neutralinojs/neutralinojs) — Lightweight cross-platform desktop app framework; 6.5.0. · area: frontend-ui
- [Ant](https://github.com/themackabu/ant/) — Small embeddable JavaScript engine built in a month. · area: runtime
- [Turbopack](https://nextjs.org/blog/turbopack-incremental-computation) — Rust-based incremental bundler in Next.js. · area: build-tooling
- [Midscene.js](https://github.com/web-infra-dev/midscene) — Vision-model-driven UI automation for web, mobile and desktop. · area: testing
- [travels](https://github.com/mutativejs/travels) — Memory-efficient undo/redo using patches; 1.0. · area: utilities
- [SonicJS](https://github.com/lane711/sonicjs) — Headless CMS for Cloudflare Workers; 2.7. · area: web-frameworks
- [@mastra/core](https://www.npmjs.com/package/@mastra/core) — TypeScript AI agent framework; 1.0. · area: ai-llm
- [Storybook](https://github.com/storybookjs/storybook/releases/tag/v10.2.0) — UI component workshop; 10.2 improves UI and story authoring. · area: frontend-ui
- [Mediabunny](https://github.com/Vanilagy/mediabunny) — In-browser toolkit for reading, writing and converting video and audio; 1.31.0. · area: frontend-ui
- [cheerio](https://www.npmjs.com/package/cheerio) — Fast HTML/XML parser with jQuery-like DOM manipulation; v1.2. · area: utilities
- [eslint-plugin-regexp](https://www.npmjs.com/package/eslint-plugin-regexp) — ESLint rules for regex mistakes and style; 3.0. · area: build-tooling
- [React Timeline Editor](https://github.com/xzdarcy/react-timeline-editor) — React component for timeline-based editors; 1.0. · area: frontend-ui
- [billboard.js](https://www.npmjs.com/package/billboard.js) — D3-based charting library; 3.18.0. · area: frontend-ui
- [Feedsmith](https://feedsmith.dev/) — Parser and generator for RSS, Atom and other feed formats; 2.9. · area: utilities
- [typed.js](https://www.npmjs.com/package/typed.js) — Typing animation library (GPL); v3.0. · area: frontend-ui
- [Regle](https://reglejs.dev/) — Headless form validation for Vue; v1.17. · area: data-validation
- [Mystral Native.js](https://github.com/mystralengine/mystralnative) — Experimental native WebGPU runtime for JS games. · area: runtime

## Worth learning next

- Shipping a Node.js CLI or service as a single executable with `--build-sea` (and what it means for Docker images).
- Heap-snapshot diffing across serverless invocations to catch slow leaks in Lambda-style functions.

## Source

- Issue on the web: https://javascriptweekly.com/issues/770
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c0159af206aaf2)
