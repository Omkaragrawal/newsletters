---
title: "Node Weekly #584: Running Gemma 3n from Node"
source: "Node Weekly"
date: 2025-07-01
topic: nodejs
tags: [node-weekly, nodejs-releases, modern-nodejs, ai-llm, ecmascript]
link: "https://nodeweekly.com/issues/584"
gmail_thread: "197c6ebab3ff5bd6"
---

## Summary

The issue opens with a mid-year recap of modern Node.js patterns (ES modules, built-in web APIs, the test runner, watch mode, the permission model) and new Node 22.17 LTS and 24.3 releases. It also covers the approval of ECMAScript 2025, Cedar-based authorization for Express, V8 WebAssembly optimizations, and a tools section led by Transformers.js 3.6 running Google's Gemma 3n model from Node.

## Key takeaways

- Node 22.17.0 LTS makes `assert.partialDeepStrictEqual()` stable, promotes several long-experimental APIs and backports some Node 24 features; 24.3.0 has nothing major.
- ECMAScript 2025 is now an approved Ecma standard; the full spec is published at tc39.es.
- AWS's Cedar policy language now has an `authorization-for-expressjs` package to add fine-grained authorization to Express APIs.
- Transformers.js 3.6 adds Gemma 3n support, so the model can run locally from Node.
- Repomix reached 1.0 (packs a repo into AI-friendly XML/Markdown), Marked hit 16.0, dotenv 17.0 shipped, and better-sqlite3 12.2 moves to SQLite 3.50.2.
- Projects can use Node's built-in `--env-file` instead of dotenv where possible.

## Links

- [Modern Node.js Patterns for 2025](https://kashw1n.com/blog/nodejs-2025/) — A review of what current Node offers out of the box: ES modules, built-in web APIs, the test runner, watch mode, the permission model and import maps. (summary from the issue)
- [Node v22.17.0 (LTS) Released](https://nodejs.org/en/blog/release/v22.17.0) — LTS release that stabilises `assert.partialDeepStrictEqual()`, promotes several experimental APIs and backports Node 24 features. (summary from the issue)
- [Node v24.3.0 (Current)](https://nodejs.org/en/blog/release/v24.3.0) — A Current release with no major new features. (summary from the issue)
- [Ecma International Approves ECMAScript 2025: What's New?](https://2ality.com/2025/06/ecmascript-2025.html) — Axel Rauschmayer's short explainer of what the newly approved ES2025 spec adds. (summary from the issue)
- [ECMAScript 2025 specification](https://tc39.es/ecma262/2025/) — The full text of the ES2025 language spec. (summary from the issue)
- [Secure Your Express APIs in 5 Minutes with Cedar](https://aws.amazon.com/blogs/opensource/secure-your-application-apis-in-5-minutes-with-cedar/) — AWS introduces the Cedar permissions language and its Express integration library for API authorization. (summary from the issue)

### In brief

- [The Node.js project has an official Bluesky account](https://bsky.app/profile/nodejs.org) — The Node project now posts updates on Bluesky. (summary from the issue)
- [Node.js Bluesky content discussion](https://github.com/nodejs/bluesky/discussions/140) — Where the project asks for feedback on what it should post. (summary from the issue)
- [A quick update on the JavaScript trademark dispute](https://deno.com/blog/deno-v-oracle4) — Ryan Dahl reports that Oracle has about a month to respond fully to Deno's petition to cancel the trademark. (summary from the issue)
- [Node.js Pride 2025](https://nodejs.org/en/blog/community/2025-pride) — A Node blog post on identity for Pride Month. (summary from the issue)
- [Profile of an early Node.js contributor](https://nodejs.org/en/blog/community/2025-06-28-Emelia-Smith) — A Node blog profile of one of the project's early contributors. (summary from the issue)

### V8

- [Speculative Optimizations for WebAssembly using Deopts and Inlining](https://v8.dev/blog/wasm-speculative-optimizations) — A deep technical post on two new V8 techniques, deoptimisation support and inlining, that speed up WebAssembly. (summary from the issue)

### Articles and videos

- [How to Use NestJS as a Signaling Server for WebRTC Video Chat](https://www.telerik.com/blogs/how-to-use-nestjs-signaling-server-webrtc-video-chat) — Tutorial on building a NestJS signaling server for WebRTC video calls. (summary from the issue)
- [How to Write Compelling Software Release Announcements](https://refactoringenglish.com/chapters/release-announcements/) — Guidance on writing clear, useful release announcements. (summary from the issue)
- [Using Claude Code to Build a GitHub Actions Workflow](https://www.youtube.com/watch?v=VC6dmPcin2E) — Simon Willison's video on using an AI coding agent to build a CI workflow; the approach carries over to JavaScript. (summary from the issue)
- [Why does my Node multiplayer game lag at 500 players with low CPU?](https://news.ycombinator.com/item?id=44389408) — Hacker News thread discussing a Node game server's latency problem despite low CPU use. (summary from the issue)

### Code and tools

- [Transformers.js 3.6 release](https://github.com/huggingface/transformers.js/releases/tag/3.6.0) — Hugging Face's release adding support for Google's Gemma 3n model in JavaScript and Node. (summary from the issue)
- [Introducing Gemma 3n: developer guide](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/) — Google's guide to the Gemma 3n on-device model. (summary from the issue)
- [apple-on-device-ai](https://github.com/Meridius-Labs/apple-on-device-ai) — Unofficial library for using Apple's new on-device foundation models on macOS Tahoe from Node. (summary from the issue)
- [Repomix](https://repomix.com/) — Tool that packs a code repository into AI-friendly formats like XML or Markdown, now stable at 1.0. (summary from the issue)
- [Repomix 1.0.0 release](https://github.com/yamadashy/repomix/releases/tag/v1.0.0) — Release notes for the 1.0 milestone. (summary from the issue)
- [Marked](https://marked.js.org/) — Fast Markdown parser and compiler, now at 16.0. (summary from the issue)
- [Marked demo](https://marked.js.org/demo/) — Online demo of the Marked parser. (summary from the issue)
- [whatsapp-api-js](https://github.com/Secreto31126/whatsapp-api-js) — Library for WhatsApp's official API, for developers with a Meta Business app that has the API enabled. (summary from the issue)
- [dotenv](https://github.com/motdotla/dotenv) — The `.env` loader reaches v17.0, for projects not yet on Node's built-in support. (summary from the issue)
- [Node `--env-file` docs](https://nodejs.org/dist/latest-v22.x/docs/api/cli.html#--env-fileconfig) — Node's built-in flag for loading environment files. (summary from the issue)
- [Electron 37.0.0](https://www.electronjs.org/blog/electron-37-0) — Release post for the desktop app toolkit's new major. (summary from the issue)
- [npm-package-json-lint](https://github.com/tclindner/npm-package-json-lint) — Linter for `package.json` files, now at 9.0. (summary from the issue)
- [openai-node](https://github.com/openai/openai-node) — Official OpenAI SDK; 5.8.0 adds webhooks and deep research support. (summary from the issue)
- [OpenAI webhooks guide](https://platform.openai.com/docs/guides/webhooks) — OpenAI's docs on receiving webhook events. (summary from the issue)
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Synchronous SQLite library; 12.2 updates to SQLite 3.50.2. (summary from the issue)
- [xero-node](https://github.com/XeroAPI/xero-node) — Node SDK for the Xero accounting platform, now at 13.0. (summary from the issue)
- [Mineflayer](https://github.com/PrismarineJS/mineflayer) — Library for building Minecraft bots in JavaScript, now at 4.30. (summary from the issue)
- [Undici 7.11.0 release](https://github.com/nodejs/undici/releases/tag/v7.11.0) — New release of Node's HTTP client library. (summary from the issue)

### Elsewhere in JavaScript

- [Updates from TC39](https://deno.com/blog/updates-from-tc39) — The Deno team explains nine proposals that advanced at recent TC39 meetings, with sample code. (summary from the issue)
- [PLJS](https://github.com/plv8/pljs) — Postgres extension for writing database functions in JavaScript, powered by QuickJS. (summary from the issue)
- [JSConf 2025 speakers announced](https://openjsf.org/blog/jsconf-25-speakers-announced) — The speaker lineup for the October conference in Maryland. (summary from the issue)
- [Cloudflare Containers public beta](https://blog.cloudflare.com/containers-are-available-in-public-beta-for-simple-global-and-programmable/) — Cloudflare now runs container images alongside Workers in public beta. (summary from the issue)
- [Statically generated RSS feed reader](https://matklad.github.io/2025/06/26/rssssr.html) — Alex Kladov builds a server-side generated feed reader with Deno; Node would work too. (summary from the issue)
- [Temporal proposal](https://tc39.es/proposal-temporal/) — The Temporal date/time API spec, now a Stage 3 draft. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 22.17.0 LTS stabilises assert.partialDeepStrictEqual and backports Node 24 features, 24.3.0 is a minor Current release. · area: runtime
- [Cedar authorization for Express](https://github.com/cedar-policy/authorization-for-expressjs) — Adds Cedar policy-based authorization to Express APIs. · area: security
- [Cedar](https://www.cedarpolicy.com/en) — AWS's open policy language for permissions. · area: security
- [Transformers.js](https://github.com/huggingface/transformers.js) — Runs Hugging Face models in JS; 3.6 adds Gemma 3n support. · area: ai-llm
- [apple-on-device-ai](https://github.com/Meridius-Labs/apple-on-device-ai) — Unofficial bindings for Apple's on-device foundation models on macOS. · area: ai-llm
- [Repomix](https://github.com/yamadashy/repomix) — Packs a codebase into AI-friendly formats; 1.0 is the stable release. · area: ai-llm
- [marked](https://github.com/markedjs/marked) — Markdown parser and compiler; 16.0 released. · area: utilities
- [whatsapp-api-js](https://github.com/Secreto31126/whatsapp-api-js) — Client for WhatsApp's official Cloud API. · area: http-networking
- [dotenv](https://github.com/motdotla/dotenv) — Loads .env files into process.env; 17.0 released. · area: utilities
- [Electron](https://www.electronjs.org/) — Cross-platform desktop app toolkit; 37.0.0 released. · area: frontend-ui
- [npm-package-json-lint](https://github.com/tclindner/npm-package-json-lint) — Lints package.json files; 9.0 released. · area: build-tooling
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; 5.8.0 adds webhooks and deep research. · area: ai-llm
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Synchronous SQLite bindings; 12.2 bundles SQLite 3.50.2. · area: databases-orms
- [xero-node](https://github.com/XeroAPI/xero-node) — SDK for the Xero accounting API; 13.0 released. · area: http-networking
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bot library; 4.30 released. · area: utilities
- [undici](https://github.com/nodejs/undici) — Node's HTTP/1.1 client and fetch engine; 7.11 released. · area: http-networking
- [PLJS](https://github.com/plv8/pljs) — Postgres extension for JavaScript functions on QuickJS. · area: databases-orms
- [NestJS](https://www.npmjs.com/package/@nestjs/core) — Server framework used as a WebRTC signaling server in a tutorial. · area: web-frameworks
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — AI coding agent CLI used to build a GitHub Actions workflow. · area: ai-llm
- [Cloudflare Containers](https://blog.cloudflare.com/containers-are-available-in-public-beta-for-simple-global-and-programmable/) — Container runtime integrated with Workers, in public beta. · area: devops-infra
- [Deno](https://deno.com/) — JavaScript runtime used for a server-generated RSS reader. · area: runtime

## Worth learning next

- Policy-based authorization (Cedar or similar) for Express/Nest APIs instead of ad-hoc role checks.
- Running small LLMs locally in Node with Transformers.js for offline or cheap inference.
- Replacing dotenv with Node's `--env-file` in services already on Node 20+.

## Source

- Issue on the web: https://nodeweekly.com/issues/584
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/197c6ebab3ff5bd6)
