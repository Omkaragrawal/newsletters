---
title: "Node Weekly #417: Security"
source: "Node Weekly"
date: 2021-12-09
topic: nodejs
tags: [node-weekly, npm-security, two-factor-auth, memory-limits, schema-validation]
link: "https://nodeweekly.com/issues/417"
gmail_thread: "17d9f87b8514a7f1"
---

## Summary

GitHub announces enhanced login verification and enforced 2FA for publishers of high-impact npm packages from early 2022, and Jack Franklin makes the case for committing node_modules to source control. The issue also explains Node's memory limits, TLS fingerprinting of Node clients, and releases such as Chalk 5.0, jsdom 19 and npm 8.2.0, with tools like Nock, Ink and Zod.

## Key takeaways

- npm will require 2FA for maintainers of high-impact packages from early 2022, with enhanced login verification for others.
- Committing node_modules gives reproducible builds and reviewable dependency changes, as the Chrome DevTools team does.
- Node's heap has a default limit; know how to raise it and how to spot leaks before the process runs out of memory.
- The way Node makes TLS requests can fingerprint it as a bot; Tim Perry shows how to vary that.
- Chalk 5.0 is pure ESM; TypeScript users should stay on Chalk 4 until TypeScript 4.6.
- Nock mocks HTTP for isolated client tests; Zod gives schema validation with inferred static types.

## Links

### Top stories

- [Enrolling npm Publishers in Enhanced Login Verification and 2FA Enforcement](https://github.blog/2021-12-07-enrolling-npm-publishers-enhanced-login-verification-two-factor-authentication-enforcement/) — GitHub plans enforced 2FA for publishers of high-impact npm packages in early 2022. (summary from the issue)
- [Why You Should Check-In Your Node Dependencies](https://www.jackfranklin.co.uk/blog/check-in-your-node-dependencies/) — Jack Franklin argues for committing node_modules, drawing on Chrome DevTools experience. (summary from the issue)

### In brief

- [npm 8.2.0 release](https://github.com/npm/cli/releases/tag/v8.2.0) — npm 8.2.0 is out. (summary from the issue)
- [Improving GitHub Code Search](https://github.blog/2021-12-08-improving-github-code-search/) — GitHub is overhauling code search, with a waitlist to try it. (summary from the issue)
- [Chalk 5.0 release](https://github.com/chalk/chalk/releases/tag/v5.0.0) — The terminal styling library is now pure ESM. (summary from the issue)
- [TypeScript issue #46452](https://github.com/microsoft/TypeScript/issues/46452) — The TypeScript issue explaining why TS users should wait for 4.6 before Chalk 5. (summary from the issue)

### Articles

- [On Node.js Memory Limits: What You Should Know](https://blog.appsignal.com/2021/12/08/nodejs-memory-limits-what-you-should-know.html) — How Node manages memory and how to handle limits and leaks early. (summary from the issue)
- [Fighting TLS Fingerprinting with Node](https://httptoolkit.tech/blog/tls-fingerprinting-node-js/) — How TLS handshakes identify clients, and how Node clients can avoid it. (summary from the issue)
- [Creating Views with Postgres and TypeORM](https://wanago.io/2021/12/06/views-postgresql-typeorm/) — Marcin Wanago creates Postgres views through TypeORM. (summary from the issue)
- [How to Set Up Server Side Rendering with React, Express.js and esbuild](https://devtails.xyz/how-to-set-up-server-side-rendering-ssr-with-react-and-esbuild) — Building SSR with React, Express and esbuild. (summary from the issue)

### Code and tools

- [graphql-request](https://github.com/prisma-labs/graphql-request) — Minimal GraphQL client for scripts and simple apps. (summary from the issue)
- [CSSO 5.0](https://github.com/css/csso) — CSS minifier with structural optimisations; 5.0 adds ESM and Selectors Level 4 support. (summary from the issue)
- [node-datachannel](https://github.com/murat-dogan/node-datachannel) — Node bindings for libdatachannel's C++17 WebRTC and WebSockets. (summary from the issue)
- [Nock](https://github.com/nock/nock) — HTTP server mocking and expectations for testing clients in isolation. (summary from the issue)
- [Ink 3.2](https://github.com/vadimdemedes/ink) — Build interactive CLI apps with React components. (summary from the issue)
- [github-unstar](https://github.com/tpkahlon/github-unstar) — Script to unstar all your starred GitHub repos. (summary from the issue)
- [async-sema](https://github.com/vercel/async-sema) — Semaphore for limiting concurrency with async/await. (summary from the issue)
- [jsdom 19.0](https://github.com/jsdom/jsdom) — Pure JavaScript web standards for Node, version 19. (summary from the issue)
- [Multer](https://github.com/expressjs/multer) — Middleware for multipart/form-data uploads. (summary from the issue)
- [Zod](https://github.com/colinhacks/zod) — TypeScript-first schema validation with static type inference. (summary from the issue)

## Packages and tools

- [npm](https://github.com/npm/cli/releases/tag/v8.2.0) — Package manager; 8.2.0 and upcoming 2FA enforcement. · area: security
- [chalk](https://github.com/chalk/chalk) — Terminal styling; 5.0 is pure ESM. · area: cli-terminal
- [typeorm](https://www.npmjs.com/package/typeorm) — ORM used to create Postgres views. · area: databases-orms
- [esbuild](https://www.npmjs.com/package/esbuild) — Bundler used for SSR builds. · area: build-tooling
- [graphql-request](https://github.com/prisma-labs/graphql-request) — Minimal GraphQL client. · area: http-networking
- [csso](https://github.com/css/csso) — CSS minifier; 5.0. · area: build-tooling
- [node-datachannel](https://github.com/murat-dogan/node-datachannel) — WebRTC data channels for Node. · area: http-networking
- [nock](https://github.com/nock/nock) — HTTP mocking for tests. · area: testing
- [ink](https://github.com/vadimdemedes/ink) — React for CLIs; 3.2. · area: cli-terminal
- [github-unstar](https://github.com/tpkahlon/github-unstar) — Bulk unstar script. · area: utilities
- [async-sema](https://github.com/vercel/async-sema) — Async semaphore. · area: utilities
- [jsdom](https://github.com/jsdom/jsdom) — DOM for Node; 19.0. · area: testing
- [multer](https://github.com/expressjs/multer) — Multipart upload middleware. · area: web-frameworks
- [zod](https://github.com/colinhacks/zod) — Schema validation with type inference. · area: data-validation

## Worth learning next

- Tuning --max-old-space-size and finding leaks with heap snapshots.
- Validating request bodies and config with Zod and sharing the inferred types.

## Source

- Issue on the web: https://nodeweekly.com/issues/417
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17d9f87b8514a7f1)
