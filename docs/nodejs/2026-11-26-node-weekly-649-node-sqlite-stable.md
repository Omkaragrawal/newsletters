---
title: "node:sqlite marked stable"
source: "Node Weekly"
date: 2026-11-26
topic: nodejs
tags: [nodejs, sqlite, npm-security, fastify, aws-lambda, coding-agents]
link: "https://nodeweekly.com/issues/649"
gmail_thread: "1a218dfb5afe6d37"
---

## Summary

Node Weekly #649 leads with the built-in `node:sqlite` module being marked stable in the latest Node 27 alpha, plus a look at how frameworks that vendor dependencies can hide vulnerabilities from `npm audit`. Other items: AWS Lambda support for Node.js 26, critical security fixes in several Fastify plugins, a proposal for a built-in pprof CPU profiler, and two pieces on making codebases work better with coding agents.

## Key takeaways

- `node:sqlite` is stable as of the Node 27 alpha, more than two years after its experimental debut; no native addon needed.
- `npm audit` can report zero issues for an app whose framework vendors (bundles) its dependencies; audit the bundled packages separately.
- Fastify plugins had critical fixes: middleware bypasses in @fastify/express and @fastify/middie, and request smuggling in @fastify/reply-from; update if you use them.
- AWS Lambda now offers Node.js 26 as a managed runtime and container base image.
- An open Node PR proposes a built-in pprof CPU profiler ported from Datadog's work; Node's main branch moved to the faster Ada 4.1 URL parser.
- Making a monorepo agent-friendly (feature folders, strict lint rules, more tests) surfaced long-standing bugs; a benchmark study found agents solved JavaScript issues at least as often as TypeScript ones.
- Also noted: a production memory-leak hunt in a NestJS app, refactoring a Fastify app for testability, ioredis 6.1 and Awilix 14.0 releases.

## Links

### Featured

- [Your Tools Are Hiding npm Audits From You](https://www.zachleat.com/web/npm-audit-report/) — Zach Leatherman shows that `npm audit` on a fresh Next.js app can report zero issues because Next.js vendors its own dependencies, while auditing those bundled packages finds critical problems. He criticises project generators that hide audit output and argues for transparent audits.
- [Prototype Pollution Report](https://ppr.zachleat.dev/) — A dashboard of npm audit results over time for official framework packages, with a weather-style forecast per framework. At the time of reading Vite was clean while Gatsby and Nuxt had large shares of affected packages.
- [node:sqlite is Now Marked Stable](https://github.com/nodejs/node/pull/67654) — A docs-only PR that marks the built-in `node:sqlite` module stable. Removing the `--experimental-sqlite` flag is left to a later semver-major PR.
- [Built-in SQLite module docs](https://nodejs.org/download/release/v27.0.0-alpha.0.2.0/docs/api/sqlite.html) — Reference for `node:sqlite` (added in 22.5, stable in 27.0.0-alpha.0.2.0): a synchronous API with a database class for file or in-memory databases, prepared statements, an SQL tag store that caches statements for template literals, blobs, limits and custom aggregate functions.
- [Node 27 alpha (0.2.0)](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.2.0) — Alpha release that deprecates `util.TextDecoder` and `util.TextEncoder`, adds several minor `http2` features and includes the sqlite stability and error-handling changes.

### In brief

- [AWS Lambda now supports Node.js 26](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-nodejs-26/) — AWS announced a Node.js 26 managed runtime and base image in all regions, bringing features such as the Temporal API, with support planned until April 2029.
- [A flurry of security fixes for Fastify plugins](https://corgea.com/research/cve-2026-133120-133250-133212-124289-fastify-express-middie-reply-from-november-2026) — Corgea's write-up of 26 advisories across eight Fastify plugins from 16 to 20 November. Critical ones: path-scoped middleware bypasses in @fastify/express 4.0.10 and @fastify/middie 9.3.8, request smuggling in @fastify/reply-from 12.9.1 and forged uploads in @fastify/multipart 10.1.9.
- [Open PR: built-in pprof CPU profiler](https://github.com/nodejs/node/pull/67779) — Proposes an experimental `node:perf_hooks/pprof` module ported from @datadog/pprof that writes wall-time CPU profiles in pprof format without a native addon. A reviewer argues pprof is a format, not a profiler, so core should convert V8's existing CPU profiles instead.
- [Datadog's pprof-nodejs](https://github.com/DataDog/pprof-nodejs) — Datadog's fork of Google's pprof support for Node: a native-backed package that collects wall-time and heap profiles you can view with the pprof CLI.
- [Node's main branch now uses Ada 4.1](https://github.com/nodejs/node/pull/67624) — Automated dependency PR updating the bundled Ada URL parser to 4.1.1; merged after review.
- [Ada 4.1 release notes](https://github.com/ada-url/ada/releases/tag/v4.1.0) — Mostly a performance release: SIMD speedups including an AVX-512 path for IPv6 hosts, faster percent-decoding and encoding, quicker `can_parse` for HTTP(S) URLs and fewer allocations in setters.
- [Vercel's eve agent framework](https://vercel.com/eve) — Product page for eve, an open-source framework for production AI agents in the style of Next.js: Markdown for instructions and skills, TypeScript for tools, durable by default, with multi-tenancy and integrations such as Slack and GitHub.
- [eve has reached 1.0](https://vercel.com/blog/eve-is-now-generally-available) — eve 1.0 is generally available after more than 230 preview releases, with lower latency, cheaper long sessions, memory across interactions, multiplayer sessions and more integrations.
- [CascadiaJS 2027](https://cascadiajs.com/) — Web and AI conference on 7 and 8 June 2027 at the Seattle Convention Center.
- [CascadiaJS CFP](https://cfp.cascadiajs.com/) — Call for presenters open until 10 January 2027; proposals are two-minute videos submitted through a form or by connecting an agent to the site's MCP server.

### Articles and tutorials

- [How I Fixed 55 Bugs in a Week by Making My Monorepo More Agent-Friendly](https://www.devas.life/how-i-fixed-55-bugs-in-a-week-by-making-my-monorepo-more-agent-friendly/) — Takuya Matsuyama reorganised Inkdrop by feature, enforced import boundaries with a strict oxlint config (over 11,000 findings) and wrote component tests before each fix, which surfaced about 55 bugs. His lesson: the codebase is the agent's memory, so deterministic checks beat more instructions.
- [Inkdrop](https://www.inkdrop.app/) — A Markdown note-taking app for developers that syncs across devices and exposes notes to AI agents through an MCP server.
- [Do Agents Really Do Better With TypeScript?](https://evilmartians.com/chronicles/type-errors-cost-our-coding-agents-under-one-percent-of-their-time) — Evil Martians found typed and dynamic languages solved about 65% of comparable SWE-bench-style tasks, and TypeScript did not beat JavaScript once task labels were fixed. In their Rails tests, adding Sorbet or RBS did not change solve rates and type errors took under 1% of agent time.
- [Ranking Languages and Runtimes by MIME Base64 Decoding Speed](https://lemire.me/blog/2026/11/20/decoding-base64-email-attachments/) — Daniel Lemire benchmarks decoding line-wrapped base64 (as in email and PEM) across languages. Implementations that use simdutf handle line breaks without a slow path, C++ with simdutf topped the ranking at about 18.4 GB/s and PHP jumped to second after adopting simdutf; Node, Bun and Deno also rank near the top.
- [simdutf](https://github.com/simdutf/simdutf) — Daniel Lemire's SIMD library for fast Unicode validation and transcoding and base64, used by Node, Bun and Deno (newsletter blurb).
- [Finding a Memory Leak in a Production NestJS App](https://dev.to/nestjs/finding-a-memory-leak-in-a-nestjs-app-in-production-48km) — A guide to NestJS leaks, mostly singleton providers that keep growing caches or per-request listeners alive. It recommends comparing heap snapshots in Chrome DevTools, watching heap trends, then adding size limits or TTLs, request-scoped loaders and listener cleanup.
- [5 Steps to Refactor a Fastify App for Testing and Growth](https://lirantal.com/blog/refactor-fastify-app-testing-growth) — Liran Tal separates app building from server start, wraps Prisma in a plugin with a clear lifecycle, autoloads infrastructure and feature routes, keeps JSON schemas next to handlers and tests with `inject()`. The theme is designing around ownership of resources.

### Code and tools

- [Jimp 2: Image Processing in Plain JavaScript](https://jimp-dev.github.io/jimp/) — Jimp is an MIT-licensed image library for Node and the browser written entirely in JavaScript, so there are no native dependencies to compile.
- [Jimp 2.0](https://github.com/jimp-dev/jimp/releases/tag/v2.0.0) — First of three releases in one week that fix long-standing quirks (newsletter blurb).
- [Jimp 2.1](https://github.com/jimp-dev/jimp/releases/tag/v2.1.0) — Follow-up release in the 2.x series (newsletter blurb).
- [Jimp 2.2](https://github.com/jimp-dev/jimp/releases/tag/v2.2.0) — Latest 2.x release, part of the same burst of updates (newsletter blurb).
- [Jimp drawing API](https://jimp-dev.github.io/jimp/concepts/drawing/) — New drawing methods for antialiased lines, rectangles, ellipses, polygons, SVG paths and flood fills with solid or gradient fills, stroke options, dithering and exported rasterisers for plugins.
- [Jimp playground](https://jimp-dev.github.io/jimp/playground/) — In-browser tool to try Jimp methods on your own images and copy the matching code.
- [ImageScript 4.0](https://github.com/imagescript/ImageScript/releases/tag/v4.0.0) — Smaller image library that reads and writes WebP, AVIF and JPEG XL in pure TypeScript with no WASM (newsletter blurb).
- [Reintroducing Stricli: Bloomberg's Framework for Type-Safe CLIs](https://bloomberg.github.io/js-blog/post/reintroducing-stricli/) — Bloomberg's post on Stricli, open-sourced in 2024: arguments are type-checked at compile time and runtime, help and errors come from the same config, and commands are lazy-loaded with dynamic `import()`. It notes agents work well with it and offers an llms.txt version of the docs.
- [Stricli](https://bloomberg.github.io/stricli/) — Project site for the TypeScript CLI library with type-safe flags, no runtime dependencies, ESM and CommonJS support and dynamic shell autocomplete.
- [binary-parser 3.0: Declaratively Build Parsers for Binary Data](https://github.com/keichi/binary-parser) — A parser builder where you chain methods describing a binary format and get an efficient parser. The README covers the ES module build and renamed methods such as `seek()` (formerly `skip()`).
- [binary-parser examples](https://github.com/keichi/binary-parser/tree/master/example) — Example parsers for formats such as BMP, Java class files, ELF32, IP packets, JPG, MBR and tar, recently updated for ESM.
- [Flatbush 4.9](https://github.com/mourner/flatbush) — Fast static spatial index for 2D points and rectangles (newsletter blurb).
- [Indexing is now up to 2.7x faster](https://github.com/mourner/flatbush/releases/tag/v4.8.0) — Flatbush 4.8 release that speeds up indexing on large inputs (newsletter blurb).
- [memoize-one 7.0](https://github.com/alexreardon/memoize-one) — Memoization helper that caches only the result for the latest arguments (newsletter blurb).
- [DOMPurify 3.5](https://github.com/cure53/DOMPurify) — Fast XSS sanitiser for HTML, MathML and SVG that also runs server-side (newsletter blurb).
- [jsdom](https://github.com/jsdom/jsdom) — JavaScript implementation of web standards used to run DOMPurify in Node (newsletter blurb).
- [ioredis 6.1](https://github.com/redis/ioredis) — Performance-focused Redis client (newsletter blurb).
- [Awilix 14.0](https://github.com/jeffijoe/awilix) — Dependency injection container for Node (newsletter blurb).

## Packages and tools

- [node:sqlite](https://nodejs.org/download/release/v27.0.0-alpha.0.2.0/docs/api/sqlite.html) — Built-in synchronous SQLite module, now stable in the Node 27 alpha. · area: databases-orms
- [Node.js 27 alpha](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.2.0) — Alpha 0.2.0 marks node:sqlite stable and deprecates util.TextEncoder and TextDecoder. · area: runtime
- [next](https://www.npmjs.com/package/next) — Next.js framework; vendors its dependencies, which hides them from npm audit. · area: web-frameworks
- [Prototype Pollution Report](https://ppr.zachleat.dev/) — Dashboard ranking framework packages by npm audit results. · area: security
- [AWS Lambda](https://aws.amazon.com/lambda/) — Serverless compute; now offers a Node.js 26 managed runtime and base image. · area: devops-infra
- [@fastify/express](https://www.npmjs.com/package/@fastify/express) — Express compatibility plugin for Fastify; 4.0.10 fixes critical middleware bypasses. · area: security
- [@fastify/middie](https://www.npmjs.com/package/@fastify/middie) — Middleware engine for Fastify; 9.3.8 fixes path-scoped middleware bypasses. · area: security
- [@fastify/reply-from](https://www.npmjs.com/package/@fastify/reply-from) — Proxy helper for Fastify; 12.9.1 fixes request smuggling. · area: http-networking
- [@fastify/multipart](https://www.npmjs.com/package/@fastify/multipart) — Multipart upload plugin; 10.1.9 stops JSON bodies being treated as uploaded files. · area: security
- [@datadog/pprof](https://www.npmjs.com/package/@datadog/pprof) — Native pprof profiler for Node; source of the proposed built-in profiler. · area: observability
- [ada](https://github.com/ada-url/ada) — Fast WHATWG URL parser behind Node's URL; 4.1 adds SIMD speedups. · area: http-networking
- [eve](https://vercel.com/eve) — Vercel's open-source framework for production AI agents; reached 1.0. · area: ai-llm
- [Inkdrop](https://www.inkdrop.app/) — Markdown notes app for developers with an MCP server for agents. · area: utilities
- [oxlint](https://www.npmjs.com/package/oxlint) — Fast Rust-based linter used with strict rules in the Inkdrop refactor. · area: build-tooling
- [simdutf](https://github.com/simdutf/simdutf) — SIMD Unicode and base64 library used by Node, Bun and Deno. · area: utilities
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework core; subject of the memory-leak guide. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Web framework; subject of the testability refactor guide. · area: web-frameworks
- [jimp](https://www.npmjs.com/package/jimp) — Pure JavaScript image processing for Node and browsers; 2.x adds a drawing API. · area: utilities
- [imagescript](https://www.npmjs.com/package/imagescript) — Pure TypeScript image library; 4.0 reads and writes WebP, AVIF and JPEG XL. · area: utilities
- [@stricli/core](https://www.npmjs.com/package/@stricli/core) — Bloomberg's type-safe CLI framework with lazy-loaded commands. · area: cli-terminal
- [binary-parser](https://www.npmjs.com/package/binary-parser) — Declarative builder for fast binary data parsers; 3.0 release. · area: utilities
- [flatbush](https://www.npmjs.com/package/flatbush) — Static spatial index for 2D points and rectangles; indexing up to 2.7x faster. · area: utilities
- [memoize-one](https://www.npmjs.com/package/memoize-one) — Memoizes only the latest call's result; 7.0 release. · area: utilities
- [dompurify](https://www.npmjs.com/package/dompurify) — XSS sanitiser for HTML, MathML and SVG; 3.5 release. · area: security
- [jsdom](https://www.npmjs.com/package/jsdom) — DOM implementation for Node, used for server-side DOMPurify. · area: testing
- [ioredis](https://www.npmjs.com/package/ioredis) — Redis client for Node; 6.1 release. · area: databases-orms
- [awilix](https://www.npmjs.com/package/awilix) — Dependency injection container for Node; 14.0 release. · area: utilities

## Worth learning next

- Using `node:sqlite` for local caches, tests and small services instead of better-sqlite3.
- Auditing vendored and transitive dependencies (npm audit, osv-scanner, SBOMs) in Node.js CI.
- Planning the Lambda runtime upgrade path to Node.js 26.

## Source

- Issue on the web: https://nodeweekly.com/issues/649
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a218dfb5afe6d37)
