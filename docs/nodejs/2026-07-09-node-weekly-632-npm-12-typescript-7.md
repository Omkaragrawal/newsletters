---
title: "Node Weekly #632: npm v12 and TypeScript 7 released"
source: "Node Weekly"
date: 2026-07-09
topic: nodejs
tags: [node-weekly, npm, typescript, nodejs-releases, supply-chain-security, linting]
link: "https://nodeweekly.com/issues/632"
gmail_thread: "19f47374cf4beed8"
---

## Summary

npm 12 is generally available with install scripts and implicit node-gyp builds off by default, and TypeScript 7.0 ships its Go-based compiler, though without an API yet. Node 26.5 adds experimental ESM text imports and `blob.textStream()`, Bun publishes the story of its AI-assisted Rust port, and Matteo Collina argues a recent HTTP/1.1 CVE did more harm than good. Tools include Sindre Sorhus's terminal-image 5 and eslint-node-test, Upyo 0.5 and webpack-dev-server 6.

## Key takeaways

- npm 12 no longer runs lifecycle scripts or implicit node-gyp builds by default; unknown `.npmrc` keys now warn instead of erroring.
- TypeScript 7.0 is out but has no programmatic API yet, so tools that need it should stay on 6.0 for now; set `moduleResolution` and `types` for `nodenext` to get the speedups.
- Node 26.5 adds experimental text imports via import attributes, `blob.textStream()` and per-iteration event-loop delay sampling in `perf_hooks`.
- The fix for CVE-2026-48931 broke node-fetch, Firebase and the official Docker images; Collina argues it should not have been a CVE.
- Every ECMAScript 2026 feature except `Math.sumPrecise` already works in Node.
- npm trusted publishing proves who published a package, not that it is safe.

## Links

### Top story

- [npm install-time security and GAT bypass-2FA deprecation](https://github.blog/changelog/2026-07-08-npm-install-time-security-and-gat-bypass2fa-deprecation/) — GitHub announces npm 12 GA, which stops running lifecycle scripts and implicit node-gyp builds by default. (summary from the issue)
- [npm 12.0.0 release](https://github.com/npm/cli/releases/tag/v12.0.0) — Release notes for npm 12. (summary from the issue)
- [npm 12 practical implications](https://socket.dev/blog/npm-12) — Socket's Sarah Gooding on what the npm 12 changes mean in practice. (summary from the issue)
- [npm CLI PR #9729](https://github.com/npm/cli/pull/9729) — Unknown `.npmrc` keys now warn rather than error. (summary from the issue)

### Releases

- [Node.js 26.5.0 (Current) Released](https://nodejs.org/en/blog/release/v26.5.0) — Richard Lau's notes: experimental ESM text imports, `blob.textStream()` and per-iteration event-loop delay sampling. (summary from the issue)
- [TC39 import text proposal](https://github.com/tc39/proposal-import-text) — The proposal behind importing text files with import attributes. (summary from the issue)
- [Node PR #62300](https://github.com/nodejs/node/pull/62300) — One of the PRs behind the 26.5 features. (summary from the issue)
- [Node PR #62935](https://github.com/nodejs/node/pull/62935) — Another PR behind the 26.5 features. (summary from the issue)

### In brief

- [Bun in Rust](https://bun.com/blog/bun-in-rust) — Jarred Sumner's account of the AI-assisted Rust port powering Bun 1.4 onward, which cost about $165k in API-priced usage. (summary from the issue)
- [Claude Fable](https://www.anthropic.com/claude/fable) — The model page linked from the Bun write-up. (summary from the issue)
- [TC39 proposal: Error code property](https://github.com/tc39/proposal-error-code-property) — James Snell proposes standardising the `code` property on `Error` that Node has long used. (summary from the issue)
- [Better Auth joins Vercel](https://better-auth.com/blog/better-auth-joins-vercel) — The framework-agnostic auth library is joining Vercel. (summary from the issue)
- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) — The Go-based compiler ships, without an API yet, so 6.0 remains a good stepping stone. (summary from the issue)
- [TypeScript native port announcement](https://devblogs.microsoft.com/typescript/typescript-native-port/) — The original announcement of the Go port. (summary from the issue)
- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — The intermediate release before 7.0. (summary from the issue)

### Articles

- [CVE-2026-48931 Shouldn't Have Been a CVE](https://adventures.nodeland.dev/archive/cve-2026-48931-shouldnt-have-been-a-cve/) — Matteo Collina's post-mortem on an HTTP/1.1 poisoning fix that broke node-fetch, Firebase and the official Docker images. (summary from the issue)
- [What's New in ECMAScript 2026](https://pawelgrzybek.com/whats-new-in-ecmascript-2026/) — Pawel Grzybek's round-up of ES2026 features, all but `Math.sumPrecise` already in Node. (summary from the issue)
- [ECMA-262 standard](https://ecma-international.org/publications-and-standards/standards/ecma-262/) — The ECMAScript specification itself. (summary from the issue)
- [You Shouldn't Trust Trusted Publishing](https://blog.yossarian.net/2026/07/07/You-shouldnt-trust-trusted-publishing) — William Woodruff argues trusted publishing is authentication, not a safety or quality signal. (summary from the issue)
- [npm trusted publishers docs](https://docs.npmjs.com/trusted-publishers) — How npm's OIDC-based trusted publishing works. (summary from the issue)
- [Why Trusted Publishing Can't Save Us](https://adventures.nodeland.dev/archive/why-trusted-publishing-can-t-save-us/) — Matteo Collina's earlier post on the same theme. (summary from the issue)
- [Node.js Worker Threads in Production](https://www.inngest.com/blog/node-worker-threads-production) — Inngest's Aaron Harper shares lessons from running worker threads at scale. (summary from the issue)

### Code and tools

- [terminal-image 5.0](https://github.com/sindresorhus/terminal-image) — Shows images in the terminal; v5 uses iTerm2's native inline image protocol instead of Kitty's. (summary from the issue)
- [eslint-node-test](https://github.com/sindresorhus/eslint-node-test) — An ESLint plugin with 82 rules for tests written with `node:test`. (summary from the issue)
- [Upyo 0.5](https://upyo.org/) — Hong Minhee's type-safe email API over SMTP and HTTP providers across Node, Deno, Bun and edge runtimes. (summary from the issue)
- [webpack-dev-server 6.0.0 release](https://github.com/webpack/webpack-dev-server/releases/tag/v6.0.0) — Moves to Express 5 and ESM, drops old Node versions and can run as a webpack plugin. (summary from the issue)
- [XO 4.0](https://github.com/xojs/xo) — An opinionated but configurable ESLint wrapper with many bundled plugins. (summary from the issue)
- [ESLint Plugin Perfectionist 5.10](https://github.com/azat-io/eslint-plugin-perfectionist) — Enforces ordering of objects, imports, types and more. (summary from the issue)
- [MongoDB Node.js Driver 7.5.0 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v7.5.0) — Adds Queryable Encryption string queries on MongoDB 9.0. (summary from the issue)
- [node-calls-python 1.2](https://github.com/hmenyus/node-calls-python) — Calls Python in-process from Node without spawning processes. (summary from the issue)
- [FoalTS 5.3 release notes](https://foalts.org/blog/2026/07/09/version-5.3-release-notes/) — The framework adds a `dev-verbose` log format. (summary from the issue)
- [Fastify 5.10.0 release](https://github.com/fastify/fastify/releases/tag/v5.10.0) — A new Fastify release. (summary from the issue)
- [feed 6.0](https://github.com/jpmonette/feed) — Generates RSS, JSON and Atom feeds. (summary from the issue)

## Packages and tools

- [npm](https://github.com/npm/cli) — Package manager; 12.0 GA turns off install scripts and implicit node-gyp builds. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 26.5 adds text imports, blob.textStream() and event-loop delay sampling. · area: runtime
- [Bun](https://bun.com/) — Runtime being ported from Zig to Rust for 1.4. · area: runtime
- [better-auth](https://better-auth.com/) — Framework-agnostic auth library, now part of Vercel. · area: security
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 7.0 ships the Go compiler without an API yet. · area: build-tooling
- [node-fetch](https://www.npmjs.com/package/node-fetch) — Fetch polyfill broken by an HTTP/1.1 CVE fix. · area: http-networking
- [terminal-image](https://github.com/sindresorhus/terminal-image) — Displays images in the terminal; 5.0 switches iTerm2 protocol. · area: cli-terminal
- [eslint-node-test](https://github.com/sindresorhus/eslint-node-test) — ESLint rules for node:test suites. · area: testing
- [Upyo](https://upyo.org/) — Cross-runtime email sending library; 0.5 released. · area: messaging-queues
- [webpack-dev-server](https://github.com/webpack/webpack-dev-server) — webpack dev server; 6.0 moves to Express 5 and ESM. · area: build-tooling
- [xo](https://github.com/xojs/xo) — ESLint wrapper; 4.0 released. · area: build-tooling
- [eslint-plugin-perfectionist](https://github.com/azat-io/eslint-plugin-perfectionist) — Sorting rules for ESLint; 5.10 released. · area: build-tooling
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 7.5 adds Queryable Encryption string queries. · area: databases-orms
- [node-calls-python](https://github.com/hmenyus/node-calls-python) — In-process Python calls from Node; 1.2 released. · area: utilities
- [FoalTS](https://foalts.org/) — Node app framework; 5.3 adds dev-verbose logging. · area: web-frameworks
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.10.0 released. · area: web-frameworks
- [feed](https://github.com/jpmonette/feed) — RSS, JSON and Atom feed generator; 6.0 released. · area: utilities

## Worth learning next

- Plan the TypeScript 6 to 7 path: which tools in the build still need the compiler API.
- Use `perf_hooks` event-loop delay data to spot blocking work in a service.

## Source

- Issue on the web: https://nodeweekly.com/issues/632
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f47374cf4beed8)
