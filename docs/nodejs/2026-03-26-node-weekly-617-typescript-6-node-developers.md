---
title: "Node Weekly #617: How TypeScript 6.0 affects Node developers"
source: "Node Weekly"
date: 2026-03-26
topic: nodejs
tags: [node-weekly, typescript, security-releases, nodejs-releases, dependency-bloat, databases]
link: "https://nodeweekly.com/issues/617"
gmail_thread: "19d2aa8178989e5d"
---

## Summary

TypeScript 6.0 shipped, and the issue closes with a checklist of the default changes that matter to Node projects. Node also put out security releases across all four maintained lines for nine vulnerabilities, including a HashDoS fix explained in depth by Joyee Cheung, and Fastify users are told to upgrade for a host-spoofing bug. Other items cover a 400MB memory mystery in a Kubernetes WebSocket pod, the three causes of JavaScript dependency bloat, Knip v6, a Knex.js revival and pnpm 11 beta.

## Key takeaways

- Node 25.8.2, 24.14.1, 22.22.2 and 20.20.2 fix nine vulnerabilities (two high), including a V8 integer-hash HashDoS issue.
- Upgrade Fastify to 5.8.3 or later to fix a protocol/host spoofing vulnerability.
- TypeScript 6.0 changes defaults: `types` is now `[]` (add `"types": ["node"]`), `strict` is on, `module` defaults to `esnext` (set `commonjs` explicitly if needed) and `rootDir` defaults to `.`.
- `--moduleResolution node` is deprecated (use `nodenext`), and `esModuleInterop: false` no longer works, so `import * as express` style imports must become default imports.
- `#/` subpath imports now work in both Node (25.4+, backported) and TypeScript 6.
- `process.memoryUsage()` can look normal while a pod uses far more memory; check native and allocator memory too.
- Knip v6 is 2-4x faster with oxc-parser, and Knex.js is under active development again with a 3.2 release.

## Links

### Top stories

- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — The release bridging the current compiler and the Go-based TypeScript 7. (summary from the issue)
- [The Node.js March 24, 2026 Security Releases](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) — Security releases for 25.x, 24.x, 22.x and 20.x fixing nine vulnerabilities, two rated high. (summary from the issue)
- [Node.js v25.8.2 (Current)](https://nodejs.org/en/blog/release/v25.8.2) — Current-line security release. (summary from the issue)
- [Node.js v24.14.1 (LTS)](https://nodejs.org/en/blog/release/v24.14.1) — LTS security release. (summary from the issue)
- [Node.js v22.22.2 (LTS)](https://nodejs.org/en/blog/release/v22.22.2) — LTS security release. (summary from the issue)
- [Node.js v20.20.2 (LTS)](https://nodejs.org/en/blog/release/v20.20.2) — LTS security release for the soon-to-retire line. (summary from the issue)
- [Developing a Minimally HashDoS Resistant, Yet Quickly Reversible Integer Hash for V8](https://nodejs.org/en/blog/vulnerability/march-2026-hashdos) — Joyee Cheung details the V8 integer hash design used in this security release. (summary from the issue)

### In brief

- [pnpm 11 Beta](https://github.com/pnpm/pnpm/releases/tag/v11.0.0-beta.0) — Preview of pnpm 11 with a SQLite-backed store, a config overhaul and stricter build security by default. (summary from the issue)
- [Deno](https://deno.com/) — Several Deno employees left the company; a staff member said unofficially that Deno is not going away. (summary from the issue)
- [Fastify releases](https://github.com/fastify/fastify/releases) — Fastify 5.8.3 and 5.8.4 fix a protocol/host spoofing vulnerability. (summary from the issue)
- [GHSA-444r-cwp2-x5xf](https://github.com/advisories/GHSA-444r-cwp2-x5xf) — The GitHub advisory for the Fastify spoofing issue. (summary from the issue)

### Articles

- [Where Did 400 Megabytes of Memory Go?](https://frn.sh/pmem/) — Investigating why one Node WebSocket pod on Kubernetes used far more memory than its peers while `process.memoryUsage()` looked fine. (summary from the issue)
- [The Three Pillars of JavaScript Bloat](https://43081j.com/2026/03/three-pillars-of-javascript-bloat) — James Garbutt blames ES3-era compat packages, single-use micro-libraries and ponyfills for long-supported APIs for oversized `node_modules`, and suggests fixes. (summary from the issue)

### Code and tools

- [Announcing Knip v6](https://knip.dev/blog/knip-v6) — Knip v6 finds unused files, exports and dependencies 2-4x faster using oxc-parser, as a drop-in upgrade. (summary from the issue)
- [Knex.js 3.2](https://knexjs.org/) — The SQL query builder for Postgres, MySQL, SQL Server, SQLite and others gets a new release. (summary from the issue)
- [Knex is back](https://knexjs.org/blog/posts/2026-03-23-welcome/) — The Knex team announces a return to active development after clearing a backlog of issues. (summary from the issue)
- [Vavite 6](https://github.com/cyco130/vavite) — Develop server-side apps with Vite; v6 adds Vite 7/8 support, server-side HMR and a separate server mode. (summary from the issue)
- [htmlparser2 12.0](https://github.com/fb55/htmlparser2) — Fast, forgiving HTML and XML parser for Node and browsers that can build a DOM. (summary from the issue)
- [Deno releases (2.7.6-2.7.8)](https://github.com/denoland/deno/releases) — Adds `NodeRuntime` CDP support, CJS/ESM detection in `deno eval` and `--cpu-prof-flamegraph`. (summary from the issue)
- [pnpm/action-setup 5.0](https://github.com/pnpm/action-setup) — The pnpm GitHub Action now runs on Node 24. (summary from the issue)
- [pnpm 10.33](https://github.com/pnpm/pnpm/releases/tag/v10.33.0) — Adds a `dedupePeers` setting to cut duplicated peer dependencies. (summary from the issue)
- [Faker 10.4](https://github.com/faker-js/faker/releases/tag/v10.4.0) — Generates realistic fake data for tests and development. (summary from the issue)
- [ws 8.20.0](https://github.com/websockets/ws) — Release of the long-standing WebSocket client and server. (summary from the issue)
- [OpenAI Node v6.33.0](https://github.com/openai/openai-node/releases/tag/v6.33.0) — New release of OpenAI's official Node library. (summary from the issue)

### TypeScript 6.0 for Node developers

- [`types` now defaults to an empty array](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#types-now-defaults-to-%5B%5D) — Type declarations are no longer all included automatically; add `"types": ["node"]`. (summary from the issue)
- [`strict` is now `true` by default](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#simple-default-changes) — Non-strict projects may see many new errors unless they set it to `false`. (summary from the issue)
- [`--moduleResolution node` is deprecated](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#deprecated:---moduleresolution-node-%28a.k.a.---moduleresolution-node10%29) — Node targets should use `nodenext`. (summary from the issue)
- [`#/` subpath imports](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#subpath-imports-starting-with-#/) — Now supported in TypeScript, matching Node 25.4+. (summary from the issue)
- [Node PR: `#/` subpath imports](https://github.com/nodejs/node/pull/60864) — The Node change that allowed imports starting with `#/`. (summary from the issue)
- [`rootDir` now defaults to `.`](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#rootdir-now-defaults-to-.) — Projects relying on an inferred common source root must set `rootDir`. (summary from the issue)
- [`esModuleInterop false` no longer works](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#deprecated:---esmoduleinterop-false-and---allowsyntheticdefaultimports-false) — Namespace imports of CommonJS modules must become default imports. (summary from the issue)

## Packages and tools

- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — 6.0 changes many defaults ahead of the native 7.0 compiler. · area: build-tooling
- [Node.js](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) — Runtime; security releases across 25, 24, 22 and 20 fix nine vulnerabilities. · area: runtime
- [V8](https://nodejs.org/en/blog/vulnerability/march-2026-hashdos) — JavaScript engine; new HashDoS-resistant integer hash. · area: runtime
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v11.0.0-beta.0) — Package manager; 11 beta and 10.33 with `dedupePeers`. · area: build-tooling
- [Deno](https://github.com/denoland/deno/releases) — Runtime; 2.7.6-2.7.8 add CDP and flamegraph features. · area: runtime
- [fastify](https://github.com/fastify/fastify/releases) — Web framework; 5.8.3/5.8.4 fix host spoofing. · area: web-frameworks
- [knip](https://knip.dev/blog/knip-v6) — Finds unused files, exports and deps; v6 uses oxc-parser. · area: build-tooling
- [oxc-parser](https://www.npmjs.com/package/oxc-parser) — Fast Rust JavaScript parser now used by Knip. · area: build-tooling
- [knex](https://knexjs.org/) — SQL query builder; 3.2 released and development revived. · area: databases-orms
- [vavite](https://github.com/cyco130/vavite) — Server-side development with Vite; v6 adds server HMR. · area: build-tooling
- [htmlparser2](https://github.com/fb55/htmlparser2) — HTML/XML parser; 12.0 released. · area: utilities
- [pnpm/action-setup](https://github.com/pnpm/action-setup) — GitHub Action for pnpm; 5.0 runs on Node 24. · area: devops-infra
- [@faker-js/faker](https://github.com/faker-js/faker/releases/tag/v10.4.0) — Fake data generator; 10.4 released. · area: testing
- [ws](https://github.com/websockets/ws) — WebSocket library; 8.20.0 released. · area: http-networking
- [openai](https://github.com/openai/openai-node/releases/tag/v6.33.0) — OpenAI's Node SDK; 6.33.0 released. · area: ai-llm

## Worth learning next

- Audit `tsconfig.json` files in backend repos against TypeScript 6's new defaults before upgrading.
- Diagnosing container memory beyond the V8 heap (RSS, native buffers, allocator fragmentation).
- HashDoS and other algorithmic-complexity attacks on hash tables in server code.

## Source

- Issue on the web: https://nodeweekly.com/issues/617
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2aa8178989e5d)
