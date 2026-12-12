---
title: "Node Weekly #642: 12 Node built-ins that replace npm packages"
source: "Node Weekly"
date: 2026-09-24
topic: nodejs
tags: [node-weekly, built-in-apis, nodejs-releases, npm, sandboxing, testing]
link: "https://nodeweekly.com/issues/642"
gmail_thread: "1a0d4635ff051ac3"
---

## Summary

Flavio Copes walks through 12 Node built-ins that can replace packages such as axios, dotenv, nodemon and chalk, and Node 26.10 adds promise-based `util.debounce()` and `util.throttle()`. Intel Macs lose official builds from Node 27, Node 20 is removed from GitHub Actions, and npm tokens can now stage releases without publishing them. Tools include Platformatic's secure-eval-worker for safer `eval()`, OWASP's CVE Lite CLI, Transformers.js 4.3 and dotenv 18.

## Key takeaways

- Built-ins like `fetch`, `--env-file`, `--watch` and `util.styleText` can replace axios, dotenv, nodemon and chalk; check each API's stability level first.
- Node 26.10 adds `util.debounce()` and `util.throttle()` with AbortSignal support, plus `util.markPromiseAsHandled()`.
- From Node 27, Intel macOS gets only experimental support and the installer is arm64-only.
- Node 20 is gone from GitHub Actions: action maintainers must switch `runs.using` to `node24` and publish a new release.
- Stage-only npm tokens let CI stage releases for 2FA approval, a migration path before bypass-2FA tokens end in January 2027.
- secure-eval-worker runs untrusted or AI-generated code with timeouts, memory caps and chosen host functions on Node 26, but it is not a true sandbox.

## Links

### Featured

- [Node.js Built-ins That Replaced npm Packages](https://flaviocopes.com/node-builtins/) — Flavio Copes covers 12 built-ins that can replace axios, dotenv, nodemon, chalk and more, with stability levels and drawbacks. (summary from the issue)
- [Node.js 26.10.0 (Current) Released](https://nodejs.org/en/blog/release/v26.10.0) — Adds promise-based `util.debounce()` and `util.throttle()` with AbortSignal, plus `util.markPromiseAsHandled()`. (summary from the issue)
- [debounce and throttle PR #65899](https://github.com/nodejs/node/pull/65899) — The PR adding the two utilities. (summary from the issue)
- [markPromiseAsHandled PR #65805](https://github.com/nodejs/node/pull/65805) — The PR adding `util.markPromiseAsHandled()`. (summary from the issue)
- [Node.js 22.23.3 (LTS)](https://nodejs.org/en/blog/release/v22.23.3) — Refreshes root certificates and dependencies (OpenSSL, npm, Undici) with minor fixes. (summary from the issue)

### In brief

- [Intel Macs drop to experimental (PR #65427)](https://github.com/nodejs/node/pull/65427) — From Node 27, x64 macOS loses official builds and the installer goes arm64-only. (summary from the issue)
- [--process-timeout flag proposal (PR #66138)](https://github.com/nodejs/node/pull/66138) — James Snell proposes a flag that kills stuck processes, even tight loops, and reports what kept them alive. (summary from the issue)
- [Node 20 no longer available in GitHub Actions](https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions) — Action authors should move `runs.using` to `node24`. (summary from the issue)
- [Smaller node binary (PR #66186)](https://github.com/nodejs/node/pull/66186) — Yagiz Nizipli shrinks the binary by about a third, from 147 MB to 95 MB on macOS arm64. (summary from the issue)
- [Yagiz Nizipli's post on the binary size work](https://x.com/yagiznizipli/status/2102476047786844494) — Notes that an AI model helped with the change. (summary from the issue)
- [A Summer of AI Optimization](https://lemire.me/blog/2026/09/22/a-summer-of-ai-optimization/) — Daniel Lemire's AI-assisted work made Ada, simdjson and simdutf faster. (summary from the issue)

### npm

- [Stage-only npm tokens for safer automation](https://github.blog/changelog/2026-09-18-stage-only-npm-tokens-for-safer-automation/) — CI can stage releases for maintainer approval with 2FA. (summary from the issue)
- [npm trusted publishers docs](https://docs.npmjs.com/trusted-publishers) — The related OIDC-based publishing option. (summary from the issue)

### Articles

- [How I Traced a Node.js Streams Bug in Duplex.from()](https://amanchadha.substack.com/p/how-i-traced-a-nodejs-streams-bug) — Aman Chadha's path from issue to PR as a first-time core contributor. (summary from the issue)
- [Publishing a Subfolder to npm](https://www.bram.us/2026/09/20/npm-publish-subfolder/) — Bramus keeps `dist/` or `src/` out of package import paths. (summary from the issue)
- [Faster SSE Responses with Async Generators and Promise.race()](https://thecodebarbarian.com/sse-yield-star.html) — Valeri Karpov speeds up server-sent events. (summary from the issue)

### Code and tools

- [Introducing secure-eval-worker](https://blog.platformatic.dev/introducing-secure-eval-worker) — Matteo Collina and Luca Maraschi's worker for running untrusted JavaScript with limits via the permission model. (summary from the issue)
- [CVE Lite CLI](https://owasp.github.io/cve-lite-cli/) — OWASP's lockfile scanner that checks OSV and npm advisories and prints the upgrade commands to run. (summary from the issue)
- [Transformers.js 4.3.0 release](https://github.com/huggingface/transformers.js/releases/tag/4.3.0) — Structured output, WebGPU on Safari 26+, DeepSeek v4 support, new docs and an agent skill. (summary from the issue)
- [Transformers.js docs](https://huggingface.co/docs/transformers.js/index) — The revamped documentation. (summary from the issue)
- [Transformers.js agent skill](https://github.com/huggingface/transformers.js/blob/main/.ai/skills/transformers-js/SKILL.md) — A skill file for AI agents. (summary from the issue)
- [Native GPU testing for Vitest and Jest](https://ben3d.ca/blog/native-gpu-testing-for-vitest-and-jest) — Ben Houston's environments provide WebGL and WebGPU contexts in Node for shader tests. (summary from the issue)
- [Superdiff 4.3](https://github.com/DoneDeal0/superdiff) — Diffs objects, arrays and text, now with line and token diffs for code. (summary from the issue)
- [Superdiff v4.3.0 release](https://github.com/DoneDeal0/superdiff/releases/tag/v4.3.0) — Release notes. (summary from the issue)
- [dotenv 18.0](https://github.com/motdotla/dotenv) — Adds a CLI and an opt-in faster parser, and replaces `-r dotenv/config` with `dotenv run --`. (summary from the issue)
- [dotenv 18.0.0 changelog](https://github.com/motdotla/dotenv/blob/master/CHANGELOG.md#1800-2026-09-17) — What changed. (summary from the issue)
- [Tinypool 2.2](https://github.com/tinylibs/tinypool) — A minimal worker pool forked from Piscina, now accepting a URL as the filename. (summary from the issue)
- [Tinypool PR #141](https://github.com/tinylibs/tinypool/pull/141) — The URL filename change. (summary from the issue)
- [NestJS 12.1.0 release](https://github.com/nestjs/nest/releases/tag/v12.1.0) — Built-in cookies, CSRF protection and security headers. (summary from the issue)
- [NestJS cookies PR #17834](https://github.com/nestjs/nest/pull/17834) — The cookie support PR. (summary from the issue)
- [NestJS CSRF PR #17836](https://github.com/nestjs/nest/pull/17836) — The CSRF protection PR. (summary from the issue)
- [mongodb-memory-server 11.3](https://github.com/typegoose/mongodb-memory-server) — Spins up real MongoDB servers for tests. (summary from the issue)
- [SuperTest 7.3](https://github.com/forwardemail/supertest) — Fluent API for testing Node HTTP servers. (summary from the issue)
- [SQL Formatter 15.9](https://github.com/sql-formatter-org/sql-formatter) — Pretty-prints SQL. (summary from the issue)

### Elsewhere in the ecosystem

- [pnpm 12.6](https://pnpm.io/blog/releases/12.6) — Dedupes versions across workspaces, keeps `node_modules` working after moves on macOS and Linux, and adds `--save-types`. (summary from the issue)
- [Linear's CI bottleneck, reworked](https://linear.app/now/ci-bottleneck-reworked) — Linear cut lint time 55% by rewriting type-aware ESLint rules as AST checks and saved 17% a month by disabling some Vitest isolation. (summary from the issue)
- [The Senior Engineer Death Spiral](https://sunilpai.dev/posts/the-senior-engineer-death-spiral/) — Sunil Pai on how going quiet to prove yourself in a new role leads to burnout. (summary from the issue)
- [Periodic table of HTML elements](https://blog.alena.rocks/en/artifacts/html-elements/) — A periodic-table view of all 115 standard HTML elements. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v26.10.0) — Runtime; 26.10 adds util.debounce and util.throttle, Node 27 drops official Intel Mac builds. · area: runtime
- [axios](https://www.npmjs.com/package/axios) — HTTP client that built-in fetch can replace. · area: http-networking
- [dotenv](https://github.com/motdotla/dotenv) — .env loader; 18.0 adds a CLI and faster parser. · area: utilities
- [nodemon](https://www.npmjs.com/package/nodemon) — File-watching restarter that node --watch can replace. · area: build-tooling
- [chalk](https://www.npmjs.com/package/chalk) — Terminal colours that util.styleText can replace. · area: cli-terminal
- [GitHub Actions](https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions) — CI platform that removed Node 20 for actions. · area: devops-infra
- [Ada](https://lemire.me/blog/2026/09/22/a-summer-of-ai-optimization/) — URL parser shipped in Node, made faster. · area: runtime
- [simdjson](https://lemire.me/blog/2026/09/22/a-summer-of-ai-optimization/) — Fast JSON parser shipped in Node, made faster. · area: runtime
- [secure-eval-worker](https://blog.platformatic.dev/introducing-secure-eval-worker) — Runs untrusted JavaScript with limits on Node 26. · area: security
- [CVE Lite CLI](https://owasp.github.io/cve-lite-cli/) — Lockfile vulnerability scanner with upgrade commands. · area: security
- [@huggingface/transformers](https://github.com/huggingface/transformers.js/releases/tag/4.3.0) — Run AI models in JavaScript; 4.3 adds structured output. · area: ai-llm
- [vitest-gpu](https://ben3d.ca/blog/native-gpu-testing-for-vitest-and-jest) — Vitest environment with WebGL and WebGPU in Node. · area: testing
- [jest-gpu](https://ben3d.ca/blog/native-gpu-testing-for-vitest-and-jest) — Jest environment with WebGL and WebGPU in Node. · area: testing
- [superdiff](https://github.com/DoneDeal0/superdiff) — Object, array and text diffing; 4.3 adds code diffs. · area: utilities
- [tinypool](https://github.com/tinylibs/tinypool) — Minimal worker thread pool; 2.2 released. · area: runtime
- [@nestjs/core](https://github.com/nestjs/nest/releases/tag/v12.1.0) — NestJS; 12.1 adds cookies, CSRF and security headers. · area: web-frameworks
- [mongodb-memory-server](https://github.com/typegoose/mongodb-memory-server) — Real MongoDB servers for tests; 11.3 released. · area: testing
- [supertest](https://github.com/forwardemail/supertest) — HTTP server testing; 7.3 released. · area: testing
- [sql-formatter](https://github.com/sql-formatter-org/sql-formatter) — SQL pretty printer; 15.9 released. · area: databases-orms
- [pnpm](https://pnpm.io/blog/releases/12.6) — Package manager; 12.6 dedupes across workspaces. · area: build-tooling

## Worth learning next

- Audit a service's dependencies for packages Node built-ins now cover.
- Move CI publishing to stage-only tokens or trusted publishing before January 2027.

## Source

- Issue on the web: https://nodeweekly.com/issues/642
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d4635ff051ac3)
