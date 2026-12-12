---
title: "Node Weekly #609: A smoother way to ship Node apps"
source: "Node Weekly"
date: 2026-01-29
topic: nodejs
tags: [node-weekly, single-executable-apps, nodejs-releases, benchmarks, redis, security]
link: "https://nodeweekly.com/issues/609"
gmail_thread: "19c0aee4ff88be9a"
---

## Summary

Node 25.5 adds a `--build-sea` flag, and Joyee Cheung explains how it turns building a single executable application into one command by moving the injection step into Node itself. The release also enables defensive mode for `node:sqlite` and adds an `ignore` option to `fs.watch`, while RepoFlow benchmarks Node 16 through 25. Other items include `npx is-my-node-vulnerable`, an r/node debate on whether to still pick Express, Node's assessment of OpenSSL's 12 CVEs, a Redis/Valkey client benchmark, LibPDF, the GitHub Copilot SDK and a Lodash security release.

## Key takeaways

- `node --build-sea` (Node 25.5) builds a single executable app in one step, with no separate postject injection.
- Node 25.5 also turns on defensive mode for `node:sqlite` by default and adds `fs.watch` `ignore` filtering.
- Run `npx is-my-node-vulnerable` to check your installed Node against known vulnerabilities.
- Of OpenSSL's 12 January CVEs, three affect Node; they will ship in regular releases because of the limited attack surface.
- A benchmark of ioredis, node-redis and Valkey GLIDE helps decide whether to stay on ioredis.
- Lodash 4.17.23 fixes CVE-2025-13465 and got a dedicated OpenJS security post, so update transitive Lodash copies.
- RepoFlow shows a big jump in Node 25 for some workloads and gradual gains elsewhere.

## Links

### Top stories

- [Improving Single Executable Application Building in Node](https://joyeecheung.github.io/blog/2026/01/26/improving-single-executable-application-building-for-node-js/) — Joyee Cheung explains how `--build-sea` moves the final injection step into Node, making SEA builds a single command. (summary from the issue)
- [Node.js 25.5.0 (Current) Released](https://nodejs.org/en/blog/release/v25.5.0) — Adds `--build-sea`, defensive mode for `node:sqlite` by default and an `ignore` option for `fs.watch`. (summary from the issue)
- [Node.js 16 to 25 Benchmarked Version-by-Version](https://www.repoflow.io/blog/node-js-16-to-25-benchmarks-how-performance-evolved-over-time) — RepoFlow's benchmarks across Node versions, with a large jump in 25 for some tasks. (summary from the issue)

### In brief

- [nr](https://github.com/dawsbot/nr) — A Rust npm script runner that may save 2-260ms per script run. (summary from the issue)
- [Would you still pick Express?](https://www.reddit.com/r/node/comments/1qkipnn/if_youre_starting_fresh_today_would_you_still/) — A popular r/node thread on choosing a framework today. (summary from the issue)
- [OpenJS security annual report 2025](https://openjsf.org/blog/openjs-security-annual-report-2025) — The Foundation's report on securing Node and other OpenJS projects. (summary from the issue)

### Articles and podcasts

- [Node.js in 2026 with Rafael Gonzaga](https://softwareengineeringdaily.com/2025/12/23/node-js-in-2026-with-rafael-gonzaga/) — Podcast with the TSC member on runtime internals, V8 performance, benchmarking pitfalls and why some speedups can't be default. (summary from the issue)
- [Node's OpenSSL Security Advisory Assessment](https://nodejs.org/en/blog/vulnerability/openssl-fixes-in-regular-releases-jan2026) — Three of OpenSSL's 12 CVEs affect Node and will be fixed in regular releases. (summary from the issue)
- [Benchmarking Popular Node.js Redis/Valkey Clients](https://glama.ai/blog/2026-01-26-redis-vs-ioredis-vs-valkey-glide) — Frank Fiegel compares Redis clients to decide whether to keep ioredis. (summary from the issue)
- [Making GitHub Actions Suck a Little Less](https://softwarefordays.com/post/github-actions-auto-retry/) — A simple auto-retry workflow for transient CI failures. (summary from the issue)
- [Vercel vs Netlify vs Cloudflare: Serverless Cold Starts Compared](https://punits.dev/blog/vercel-netlify-cloudflare-serverless-cold-starts/) — Punit Sethi measures cold starts across the three platforms. (summary from the issue)

### Code and tools

- [Introducing LibPDF](https://documenso.com/blog/introducing-libpdf-the-pdf-library-typescript-deserves) — Documenso's TypeScript library for parsing, editing, signing and generating PDFs in Node, Bun and browsers. (summary from the issue)
- [LibPDF repo](https://github.com/libpdf-js/core) — Source code for LibPDF. (summary from the issue)
- [LibPDF site](https://libpdf.documenso.com/) — Project documentation site. (summary from the issue)
- [Build an Agent into Any App with the GitHub Copilot SDK](https://github.blog/news-insights/company-news/build-an-agent-into-any-app-with-the-github-copilot-sdk/) — GitHub's SDK exposes Copilot's agentic core to Node apps. (summary from the issue)
- [clipboardy](https://github.com/sindresorhus/clipboardy) — Cross-platform API for reading and writing the system clipboard. (summary from the issue)
- [network-default-gateway](https://github.com/lucafornerone/network-default-gateway) — Finds the default network gateway on Linux, macOS and Windows from Node, Deno or Bun. (summary from the issue)
- [Lodash security overhaul](https://openjsf.org/blog/lodash-security-overhaul) — OpenJS post on Lodash 4.17.23 and its security fixes. (summary from the issue)
- [CVE-2025-13465](https://www.cve.org/CVERecord?id=CVE-2025-13465) — The Lodash vulnerability record. (summary from the issue)
- [github-webhook-handler v2.1](https://github.com/rvagg/github-webhook-handler) — Middleware that receives and verifies GitHub webhook requests. (summary from the issue)
- [CMake.js v8.0.0](https://github.com/cmake-js/cmake-js) — Native addon build tool like node-gyp, but using CMake. (summary from the issue)
- [create-dmg v8.0](https://github.com/sindresorhus/create-dmg) — Builds polished macOS DMG installers quickly. (summary from the issue)
- [FoalTS 5.2](https://github.com/FoalTS/foal/releases/tag/v5.2.0) — Release of the TypeScript web framework. (summary from the issue)
- [Neutralinojs 6.5.0](https://neutralino.js.org/docs/release-notes/framework/#v650) — Release of the lightweight desktop app framework. (summary from the issue)
- [Emscripten 5.0](https://github.com/emscripten-core/emscripten/blob/main/ChangeLog.md#500---012426) — New major version of the Emscripten toolchain. (summary from the issue)
- [pnpm v10.28.2](https://github.com/pnpm/pnpm/releases/tag/v10.28.2) — pnpm patch release. (summary from the issue)
- [npm v11.8.0](https://github.com/npm/cli/releases/tag/v11.8.0) — npm release. (summary from the issue)

### Elsewhere in the ecosystem

- [Bun v1.3.7](https://bun.com/blog/bun-v1.3.7) — JavaScriptCore update makes `async`/`await` about 35% faster, with ARM64 gains and native JSON5/JSONL parsing. (summary from the issue)
- [Bun v1.3.8](https://bun.com/blog/bun-v1.3.8) — Adds a built-in Markdown parser. (summary from the issue)
- [Bun in 100 seconds](https://www.youtube.com/watch?v=M4TufsFlv_o) — Fireship's quick Bun introduction. (summary from the issue)
- [Porting 100k lines from TypeScript to Rust using Claude Code in a month](https://blog.vjeux.com/2026/analysis/porting-100k-lines-from-typescript-to-rust-using-claude-code-in-a-month.html) — Christopher Chedeau's tips for steering agents through a large port. (summary from the issue)
- [Node.js: The Documentary](https://www.youtube.com/watch?v=LB8KwiiUGy0) — The documentary on Node's history, still worth a watch. (summary from the issue)
- [Building a JavaScript runtime in one month](https://themackabu.dev/blog/js-in-one-month) — An account of writing a new JS runtime in a month. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v25.5.0) — Runtime; 25.5 adds `--build-sea`, sqlite defensive mode and `fs.watch` ignore. · area: runtime
- [is-my-node-vulnerable](https://www.npmjs.com/package/is-my-node-vulnerable) — Checks your Node install against known vulnerabilities. · area: security
- [nr](https://github.com/dawsbot/nr) — Fast Rust npm script runner. · area: cli-terminal
- [typex-cli](https://www.npmjs.com/package/typex-cli) — Terminal typing speed test run via npx. · area: cli-terminal
- [express](https://www.npmjs.com/package/express) — Web framework debated in the r/node thread. · area: web-frameworks
- [ioredis](https://www.npmjs.com/package/ioredis) — Redis client benchmarked against alternatives. · area: databases-orms
- [redis](https://www.npmjs.com/package/redis) — node-redis client in the benchmark. · area: databases-orms
- [@valkey/valkey-glide](https://www.npmjs.com/package/@valkey/valkey-glide) — Valkey GLIDE client in the benchmark. · area: databases-orms
- [LibPDF](https://github.com/libpdf-js/core) — TypeScript PDF parsing, signing and generation. · area: utilities
- [GitHub Copilot SDK](https://github.blog/news-insights/company-news/build-an-agent-into-any-app-with-the-github-copilot-sdk/) — Embed Copilot's agent in Node apps. · area: ai-llm
- [clipboardy](https://github.com/sindresorhus/clipboardy) — System clipboard access. · area: utilities
- [network-default-gateway](https://github.com/lucafornerone/network-default-gateway) — Default gateway lookup. · area: http-networking
- [lodash](https://openjsf.org/blog/lodash-security-overhaul) — Utility library; 4.17.23 fixes CVE-2025-13465. · area: utilities
- [github-webhook-handler](https://github.com/rvagg/github-webhook-handler) — GitHub webhook receiver and verifier; 2.1 released. · area: http-networking
- [cmake-js](https://github.com/cmake-js/cmake-js) — CMake-based native addon builds; 8.0.0 released. · area: build-tooling
- [create-dmg](https://github.com/sindresorhus/create-dmg) — macOS DMG builder; 8.0 released. · area: build-tooling
- [FoalTS](https://github.com/FoalTS/foal/releases/tag/v5.2.0) — TypeScript web framework; 5.2 released. · area: web-frameworks
- [Neutralinojs](https://neutralino.js.org/docs/release-notes/framework/#v650) — Lightweight desktop framework; 6.5.0 released. · area: frontend-ui
- [Emscripten](https://github.com/emscripten-core/emscripten/blob/main/ChangeLog.md#500---012426) — LLVM to WASM toolchain; 5.0 released. · area: build-tooling
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v10.28.2) — Package manager; 10.28.2 released. · area: build-tooling
- [npm](https://github.com/npm/cli/releases/tag/v11.8.0) — Package manager; 11.8.0 released. · area: build-tooling
- [Bun](https://bun.com/blog/bun-v1.3.7) — Runtime; 1.3.7 speeds up async/await and 1.3.8 adds a Markdown parser. · area: runtime

## Worth learning next

- Webhook signature verification patterns (as in github-webhook-handler) for any inbound webhook pipeline.
- Picking a Redis/Valkey client for Node services, using the benchmark as a starting point.
- Packaging internal tools as Node single executable applications with `--build-sea`.

## Source

- Issue on the web: https://nodeweekly.com/issues/609
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c0aee4ff88be9a)
