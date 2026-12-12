---
title: "Node Weekly #564: Things people get wrong about Electron"
source: "Node Weekly"
date: 2025-01-28
topic: nodejs
tags: [node-weekly, electron, npm, security-releases, docker, bun]
link: "https://nodeweekly.com/issues/564"
gmail_thread: "194adba64696b622"
---

## Summary

Evan Hahn tells how his Zopfli experiment could have cut npm package sizes by 5% and why npm turned it down, and Electron maintainer Felix Rieseberg answers common criticisms of the framework. The January security releases landed with a high-severity worker permission bypass, Windows path fixes and HTTP/2 leak patches. Tool news is led by Bun 1.2, DBOS Transact v2, node-canvas 3.1 and Nock 14.

## Key takeaways

- The January 21, 2025 security releases cover 18.x, 20.x, 22.x and 23.x, fixing a high-severity permission bypass via workers, Windows path traversal and HTTP/2 memory leaks.
- Recompressing npm tarballs with Zopfli saves about 5%, but npm declined because it slows publishing for a modest gain.
- Multipart form-data sent with Node's `fetch` can fail when the body lacks its trailing CRLF; check your boundary formatting.
- An accidental token leak to npm showed npm and Slack auto-revoked leaked tokens while GitHub did not, so rotate secrets yourself.
- Bun 1.2 makes big Node compatibility gains; node-canvas 3.1 no longer depends on libuv or V8 directly.
- DBOS Transact v2 brings Postgres-backed durable execution to TypeScript, resuming interrupted workflows where they stopped.

## Links

### Featured

- [A Failed Attempt to Shrink All npm Packages by 5%](https://evanhahn.com/my-failed-attempt-to-shrink-all-npm-packages-by-5-percent/) — Evan Hahn used Zopfli to shrink npm tarballs and explains why npm rejected the proposal (summary from the issue)
- [npm RFC discussion on Zopfli](https://github.com/npm/rfcs/pull/595#issuecomment-1200480148) — The RFC comment thread where the trade-offs were discussed (summary from the issue)
- [Things People Get Wrong About Electron](https://felixrieseberg.com/things-people-get-wrong-about-electron/) — An Electron maintainer defends the framework's design choices against common complaints (summary from the issue)
- [Why Electron](https://www.electronjs.org/docs/latest/why-electron) — Electron's own docs on the reasoning behind its architecture (summary from the issue)
- [The January 21, 2025 Security Releases](https://nodejs.org/en/blog/vulnerability/january-2025-security-releases) — Fixes for a worker permission bypass, Windows path traversal and HTTP/2 memory leaks across 18-23 (summary from the issue)
- [Troubles with Multipart Form Data and fetch in Node](https://philna.sh/blog/2025/01/14/troubles-with-multipart-form-data-fetch-node-js/) — Phil Nash explains why multipart requests fail when the trailing CRLF is missing (summary from the issue)
- [How I Open-Sourced My Secret Access Tokens](https://adminforth.dev/blog/how-i-opensourced-my-secret-tokens/) — Ivan Borshcho leaked tokens to npm through a CI mistake and notes which services revoked them (summary from the issue)
- [A Deeper Look into Node.js Docker Images](https://labs.iximiuz.com/tutorials/how-to-choose-nodejs-container-image) — Ivan Velichko compares the official Node image variants and what each contains (summary from the issue)
- [A WebAssembly Compiler That Fits in a Tweet](https://wasmgroundup.com/blog/wasm-compiler-in-a-tweet/) — A tiny Wasm compiler that runs in Node, explained line by line (summary from the issue)

### In brief

- [Announcing NestJS 11: What's New](https://trilon.io/blog/announcing-nestjs-11-whats-new) — Trilon's full release post for NestJS 11 (summary from the issue)
- [Node EOL CVE dubbed the worst CVE of the year](https://socket.dev/blog/node-js-eol-versions-cve-dubbed-the-worst-cve-of-the-year) — Security experts criticize the CVE for EOL Node versions as hypothetical (summary from the issue)

### Code and tools

- [DBOS Transact v2](https://github.com/dbos-inc/dbos-transact-ts) — Open source Postgres-based durable execution library for TypeScript (summary from the issue)
- [DBOS docs](https://docs.dbos.dev/) — Documentation for DBOS Transact (summary from the issue)
- [Bun 1.2](https://bun.sh/blog/bun-v1.2) — Major Bun release with big Node.js compatibility gains (summary from the issue)
- [node-canvas](https://github.com/Automattic/node-canvas) — Cairo-backed canvas; 3.1 drops its direct libuv and V8 dependencies (summary from the issue)
- [Skia Canvas](https://skia-canvas.org/) — An alternative Skia-based canvas for Node mentioned alongside node-canvas (summary from the issue)
- [Emittery](https://github.com/sindresorhus/emittery) — Small async event emitter that now supports AbortController (summary from the issue)
- [Nock](https://github.com/nock/nock) — HTTP mocking and expectations library; 14.0 (summary from the issue)
- [pnpm 10.1 release](https://github.com/pnpm/pnpm/releases/tag/v10.1.0) — Package manager point release (summary from the issue)
- [Poku 3.0 release](https://github.com/wellwelwel/poku/releases/tag/v3.0.0) — Cross-platform JavaScript test runner (summary from the issue)
- [np](https://github.com/sindresorhus/np) — A better `npm publish`; 10.2 supports Bun's new lockfile (summary from the issue)
- [Node File Router](https://node-file-router.js.org/) — File-based routing for API services; 0.7 (summary from the issue)
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Run Python from Node or Node from Python; 1.2.2 (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — Official OpenAI SDK; 4.80 (summary from the issue)
- [Undici](https://github.com/nodejs/undici) — Node's HTTP client; 7.3 (summary from the issue)
- [ESLint v9.19.0 released](https://eslint.org/blog/2025/01/eslint-v9.19.0-released/) — ESLint point release (summary from the issue)

### Elsewhere in JavaScript

- [JavaScript Temporal is coming](https://developer.mozilla.org/en-US/blog/javascript-temporal-is-coming/) — Brian Smith on how Temporal will modernize date handling as browsers ship it (summary from the issue)
- [Temporal docs](https://tc39.es/proposal-temporal/docs/) — The Temporal proposal documentation (summary from the issue)
- [How long is a second in JavaScript?](https://docs.timetime.in/blog/how-long-is-a-second-in-js/) — Iago Lastra digs into timing complexities in JavaScript (summary from the issue)
- [Deno in 2024](https://deno.com/blog/deno-in-2024) — Deno's year in review, focused on Node and npm compatibility (summary from the issue)
- [ESLint 2024 year in review](https://eslint.org/blog/2025/01/eslint-2024-year-review/) — Nicholas C. Zakas recaps ESLint's 2024 (summary from the issue)
- [SRCL](https://www.sacred.computer/) — React components for terminal-style monospaced web apps (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; January 2025 security releases for 18-23. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager that rejected Zopfli recompression. · area: build-tooling
- [Electron](https://www.electronjs.org/) — Desktop app framework. · area: frontend-ui
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework; 11 released. · area: web-frameworks
- [@dbos-inc/dbos-sdk](https://github.com/dbos-inc/dbos-transact-ts) — DBOS Transact durable execution on Postgres; v2. · area: databases-orms
- [Bun](https://bun.sh/) — Runtime; 1.2 improves Node compatibility. · area: runtime
- [canvas](https://github.com/Automattic/node-canvas) — Cairo-backed canvas; 3.1. · area: utilities
- [skia-canvas](https://skia-canvas.org/) — Skia-based canvas alternative. · area: utilities
- [emittery](https://github.com/sindresorhus/emittery) — Async event emitter, adds AbortController support. · area: utilities
- [nock](https://github.com/nock/nock) — HTTP mocking; 14.0. · area: testing
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.1. · area: build-tooling
- [poku](https://github.com/wellwelwel/poku) — Test runner; 3.0. · area: testing
- [np](https://github.com/sindresorhus/np) — Publishing helper; 10.2 supports Bun's lockfile. · area: build-tooling
- [node-file-router](https://node-file-router.js.org/) — File-based API routing; 0.7. · area: web-frameworks
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Node and Python interop; 1.2.2. · area: utilities
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.80. · area: ai-llm
- [undici](https://github.com/nodejs/undici) — HTTP client; 7.3. · area: http-networking
- [eslint](https://eslint.org/) — Linter; 9.19. · area: build-tooling
- [Deno](https://deno.com/) — Runtime that reviewed its 2024. · area: runtime
- [SRCL](https://www.sacred.computer/) — Terminal-aesthetic React component suite. · area: frontend-ui

## Worth learning next

- Choosing slim vs alpine vs distroless Node images and what each removes.
- Durable execution patterns (workflows that survive restarts) with Postgres.
- Secret scanning and automatic token revocation in CI pipelines.

## Source

- Issue on the web: https://nodeweekly.com/issues/564
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/194adba64696b622)
