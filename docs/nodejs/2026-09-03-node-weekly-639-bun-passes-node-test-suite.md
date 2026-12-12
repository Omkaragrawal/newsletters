---
title: "Node Weekly #639: Bun now passes 80.5% of Node's test suite"
source: "Node Weekly"
date: 2026-09-03
topic: nodejs
tags: [node-weekly, bun, nestjs, ffi, supply-chain-security, http-clients]
link: "https://nodeweekly.com/issues/639"
gmail_thread: "1a068464e7590805"
---

## Summary

Bun 1.4 now passes about 80% of Node's own test suite, tracked on a live compatibility page, and NestJS 12 lands with ESM-first packages, Rspack instead of webpack and Standard Schema support. In Node core, `node:ffi` is now enabled by default on main and Single Executable Applications can mount bundled assets as a read-only virtual file system. Tools include Drydock for diffing npm tarballs before publishing, srvx 1.0, NVM for Windows 2.0 and Got 16 with built-in HTTP/2.

## Key takeaways

- Bun 1.4 passes roughly 80% of Node's test suite; the live page shows which areas still fall short.
- NestJS 12 moves to ESM-first packages, swaps webpack for Rspack, adds Standard Schema support and structured logging.
- `node:ffi` no longer needs a flag on main, so native C libraries can be called without addons or node-gyp, though it is still experimental and unreleased.
- Express patched six vulnerabilities across hbs, multer and morgan.
- Drydock diffs a built tarball against the last published version and flags new install scripts, network access and binaries, and can gate a publish job.
- Got 16 adds a built-in HTTP/2 client, its own DNS cache and the QUERY method; SimpleWebAuthn 14 prefers post-quantum ML-DSA-44 passkeys on Node 24.7+.

## Links

### Featured

- [NestJS 12 is now available](https://trilon.io/blog/nestjs-12-is-now-available) — Kamil Mysliwiec on ESM-first packages, Rspack replacing webpack, Standard Schema support, structured logging and a new homepage. (summary from the issue)
- [Standard Schema](https://standardschema.dev/) — The common interface for validation libraries NestJS now supports. (summary from the issue)
- [NestJS homepage](https://nestjs.com/) — The framework's redesigned site. (summary from the issue)
- [Bun Node.js test suite tracker](https://bun.com/node-test-suite) — A live page of Bun's pass rate against Node's own tests. (summary from the issue)
- [Bun v1.4](https://bun.com/blog/bun-v1.4) — The Bun 1.4 release post. (summary from the issue)
- [Bun v1.4 Node.js compatibility](https://bun.com/blog/bun-v1.4#node-js-compatibility) — The release post's compatibility section. (summary from the issue)

### In brief

- [node:ffi enabled by default (PR #65475)](https://github.com/nodejs/node/pull/65475) — Matteo Collina lands FFI without a flag on main; still experimental and unreleased. (summary from the issue)
- [SEA virtual file system (PR #65675)](https://github.com/nodejs/node/pull/65675) — Single Executable Applications can mount bundled assets read-only with `"useVfs": true`. (summary from the issue)
- [Express security releases: hbs, multer and morgan](https://expressjs.com/en/blog/2026-08-31-security-releases/) — Fixes for six vulnerabilities across three packages. (summary from the issue)
- [Proposal to drop dual ESM/CJS samples (issue #65536)](https://github.com/nodejs/node/issues/65536) — Node's issue number 2^16 proposes removing dual code samples from the API docs. (summary from the issue)

### Articles

- [Rewriting a Node.js Service in Go with AI Agents](https://www.checklyhq.com/blog/agentic-rewrite-nodejs-to-go/) — Checkly's Edvinas Janusevicius on an overnight agent port and why to build the test harness first. (summary from the issue)
- [Detecting SQLite Full Table Scans in Node.js](https://codesilva.com/programacao/2026/08/13/detecting-sqlite-full-table-scans-in-nodejs) — Reading how many rows SQLite scanned for a statement to spot full table scans. (summary from the issue)
- [Workers vs Processes in Node](https://www.thenodebook.com/worker-threads/workers-vs-processes) — Ishtmeet Singh compares worker threads with child processes for parallel work. (summary from the issue)

### Code and tools

- [Drydock](https://drydock.org/) — Jovi De Croock's tool that diffs npm tarballs against the last release and flags risky changes before publishing. (summary from the issue)
- [Drydock diff viewer](https://drydock.org/diff) — A web-based tarball diff viewer. (summary from the issue)
- [srvx 1.0](https://srvx.h3.dev/) — Pooya Parsa's single web-standard fetch handler for Node, Deno and Bun, with a CLI watcher and static serving. (summary from the issue)
- [NVM for Windows 2.0](https://docs.nvm-windows.com/features/newv2/) — A rewrite with version pinning, auto-install, a lighter shim and no admin rights needed. (summary from the issue)
- [nvm-windows repo](https://github.com/nvm-windows/nvm) — Source for NVM for Windows. (summary from the issue)
- [Got 16.0.0 release](https://github.com/sindresorhus/got/releases/tag/v16.0.0) — Built-in HTTP/2, its own DNS cache, fewer dependencies and QUERY support. (summary from the issue)
- [RFC 10008: the QUERY method](https://www.rfc-editor.org/info/rfc10008/) — The RFC defining the HTTP QUERY method. (summary from the issue)
- [SimpleWebAuthn 14.0.0 release](https://github.com/MasterKale/SimpleWebAuthn/releases/tag/v14.0.0) — Verifies post-quantum ML-DSA passkeys and prefers ML-DSA-44 at registration on Node 24.7+. (summary from the issue)
- [Restify 12.0](https://github.com/restify/node-restify) — The REST framework returns with Node 26 support and WHATWG URL instead of `url.parse()`. (summary from the issue)
- [Restify v12.0.0 breaking changes](https://github.com/restify/node-restify/releases/tag/v12.0.0) — Release notes listing the breaking changes. (summary from the issue)
- [Zod 4.5](https://zod.dev/blog/zod-4-5) — A major performance release. (summary from the issue)
- [np 12.1](https://github.com/sindresorhus/np) — Speedups to the improved publish workflow. (summary from the issue)
- [express-rate-limit 8.7](https://github.com/express-rate-limit/express-rate-limit) — Rate-limiting middleware for Express. (summary from the issue)

### Elsewhere in the ecosystem

- [htmx 4.0.0 is released](https://four.htmx.org/announcements/2026-08-28-htmx-4.0.0-is-released) — The first major htmx release in two years. (summary from the issue)
- [What's new in htmx 4](https://four.htmx.org/docs/whats-new-in-htmx-4) — The change list. (summary from the issue)
- [Major version bumps](https://yob.id.au/2026/09/01/major-version-bumps.html) — James Healy found eight glob versions across five majors in one monorepo and asks maintainers to bump majors rarely. (summary from the issue)
- [Minesweeper in 247 bytes](https://yui.dev/blog/minesweeper-in-247-bytes) — The tricks used to fit Minesweeper into 247 bytes of JavaScript. (summary from the issue)
- [2026 Node.js user survey](https://linuxfoundation.surveymonkey.com/r/nodejs-users-2026) — The survey is still open and guides core priorities. (summary from the issue)

## Packages and tools

- [@nestjs/core](https://trilon.io/blog/nestjs-12-is-now-available) — NestJS framework; 12 is ESM-first with Rspack and Standard Schema. · area: web-frameworks
- [@rspack/core](https://www.npmjs.com/package/@rspack/core) — Rust bundler now used by NestJS instead of webpack. · area: build-tooling
- [Standard Schema](https://standardschema.dev/) — Shared interface for schema validation libraries. · area: data-validation
- [Bun](https://bun.com/blog/bun-v1.4) — Runtime; 1.4 passes about 80% of Node's test suite. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; node:ffi enabled by default on main and SEA VFS support. · area: runtime
- [hbs](https://www.npmjs.com/package/hbs) — Handlebars view engine for Express with security fixes. · area: web-frameworks
- [multer](https://www.npmjs.com/package/multer) — Multipart upload middleware with security fixes. · area: web-frameworks
- [morgan](https://www.npmjs.com/package/morgan) — HTTP request logger with security fixes. · area: observability
- [Drydock](https://drydock.org/) — Diffs npm tarballs before publishing to catch risky changes. · area: security
- [srvx](https://srvx.h3.dev/) — Universal fetch-handler server for Node, Deno and Bun; 1.0 released. · area: http-networking
- [nvm-windows](https://github.com/nvm-windows/nvm) — Node version manager for Windows; 2.0 rewrite. · area: devops-infra
- [got](https://github.com/sindresorhus/got) — HTTP client; 16 adds HTTP/2, a DNS cache and QUERY. · area: http-networking
- [@simplewebauthn/server](https://github.com/MasterKale/SimpleWebAuthn) — Passkeys library; 14 adds post-quantum ML-DSA passkeys. · area: security
- [restify](https://github.com/restify/node-restify) — REST framework; 12.0 adds Node 26 support. · area: web-frameworks
- [zod](https://zod.dev/blog/zod-4-5) — Schema validation; 4.5 is a performance release. · area: data-validation
- [np](https://github.com/sindresorhus/np) — Better npm publish; 12.1 is faster. · area: build-tooling
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting for Express; 8.7 released. · area: security
- [htmx](https://four.htmx.org/announcements/2026-08-28-htmx-4.0.0-is-released) — Hypermedia library; 4.0 released. · area: frontend-ui
- [glob](https://www.npmjs.com/package/glob) — File globbing package used as a case study of too many majors. · area: utilities

## Worth learning next

- Experiment with `node:ffi` for calling a native library without writing an addon.
- Add a tarball diff step (Drydock or `npm pack` diffs) to a package release pipeline.

## Source

- Issue on the web: https://nodeweekly.com/issues/639
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a068464e7590805)
