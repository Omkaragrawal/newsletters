---
title: "Node Weekly #471: Automating the desktop with Node"
source: "Node Weekly"
date: 2023-01-26
topic: nodejs
tags: [node-weekly, nodejs-releases, durable-execution, supply-chain-security, testing]
link: "https://nodeweekly.com/issues/471"
gmail_thread: "185ef67868ca2852"
---

## Summary

Nut.js 3.0, a library for driving the keyboard, mouse and screen from Node, leads this issue, alongside a Temporal piece on durable execution for reliable distributed systems. Node 19.5 is a quiet release while Deno 1.30 gains built-in access to Node modules; GitHub explains Dependabot fixes for transitive npm dependencies and Eleventy 2.0 enters beta. Tools include the Opossum circuit breaker, an S3-backed `fs` replacement, Jazzer.js fuzzing, Modern Errors and Mock Service Worker 1.0.

## Key takeaways

- Nut.js 3.0 automates keyboard, pointer and image matching on Windows, macOS and Linux from Node; some extensions are sponsor-only.
- Durable execution (Temporal) lets a workflow survive crashes and retries by persisting its progress, instead of hand-rolled queues and state machines.
- Deno 1.30 can import built-in Node modules like `fs` and `process` directly.
- Dependabot can now raise security updates for vulnerable transitive npm dependencies, not only direct ones.
- Opossum 7.1 wraps async functions in a circuit breaker that trips on timeouts or an error-rate threshold.
- Mock Service Worker 1.0 intercepts outgoing requests in both browser and Node with Express-like route handlers, useful for API mocking in tests.
- Jazzer.js 1.2 brings coverage-guided fuzzing to JavaScript with libFuzzer fork mode.

## Links

- [Nut.js 3.0: Use Node for Desktop Automation](https://nutjs.dev/) — Simon Hofmann's library for controlling keyboard, pointer and on-screen images from Node across the three major desktop OSes. (summary from the issue)
- [Nut.js 3.0.0 release notes](https://nutjs.dev/blog/release300) — What changed in the 3.0 release of Nut.js. (summary from the issue)
- [Building Reliable Distributed Systems in Node](https://temporal.io/blog/building-reliable-distributed-systems-in-node) — Loren Sands-Ramshaw explains durable execution and how Temporal coordinates workflows so they survive failures. (summary from the issue)

### In brief

- [Node v19.5.0 (Current)](https://nodejs.org/en/blog/release/v19.5.0/) — A release made of small tweaks, fixes and dependency updates. (summary from the issue)
- [Deno 1.30](https://deno.com/blog/v1.30) — Deno adds first-class support for importing Node's built-in modules such as `fs` and `process`. (summary from the issue)

### Articles

- [Unlocking Security Updates for Transitive Dependencies with npm](https://github.blog/2023-01-19-unlocking-security-updates-for-transitive-dependencies-with-npm/) — Bryan Dragon of GitHub explains how Dependabot now updates vulnerable indirect npm dependencies. (summary from the issue)
- [Dependabot unlocks transitive dependencies for npm projects](https://github.blog/changelog/2022-09-07-dependabot-unlocks-transitive-dependencies-for-npm-projects/) — The GitHub changelog entry announcing the feature. (summary from the issue)
- [First Beta of Eleventy v2.0 Released](https://www.11ty.dev/blog/eleventy-v2-beta/) — Zach Leatherman announces the Eleventy 2.0 beta, whose large changes need a long beta period. (summary from the issue)
- [Eleventy 2.0 beta video](https://www.youtube.com/watch?v=TcTR0TLqM3I) — A video walkthrough accompanying the Eleventy 2.0 beta announcement. (summary from the issue)
- [Packaging Rust Apps for the npm Registry](https://blog.orhun.dev/packaging-rust-for-npm/) — Orhun Parmaksız shows how to distribute Rust binaries through npm, with Node used to launch them. (summary from the issue)
- [You Might Not Need An ORM](https://sometechblog.com/posts/you-might-not-need-an-orm/) — The author explains why they moved away from Prisma to plainer database access. (summary from the issue)

### Code and tools

- [Opossum 7.1: A Circuit Breaker for Async Functions](https://nodeshift.dev/opossum/) — Red Hat's circuit breaker that fails fast after a timeout or once errors pass a threshold. (summary from the issue)
- [s3fs: Drop-In AWS S3 Backed fs Replacement](https://github.com/cyclic-software/s3fs) — Cyclic's library exposing `fs`-style methods that read and write S3 instead of local disk. (summary from the issue)
- [Jazzer.js: Coverage-Guided, In-Process Fuzzing for Node](https://github.com/CodeIntelligenceTesting/jazzer.js) — A fuzzer for JavaScript code; v1.2 adds libFuzzer fork mode. (summary from the issue)
- [Jazzer.js 1.2.0 release](https://github.com/CodeIntelligenceTesting/jazzer.js/releases/tag/v1.2.0) — Release notes for the fork-mode update. (summary from the issue)
- [libFuzzer](https://llvm.org/docs/LibFuzzer.html) — LLVM's in-process, coverage-guided fuzzing engine that Jazzer.js builds on. (summary from the issue)
- [Modern Errors](https://github.com/ehmicky/modern-errors) — A library for defining and wrapping error classes with plugins, in Node and browsers. (summary from the issue)
- [Mock Service Worker 1.0](https://mswjs.io/) — An API mocking library that intercepts requests in browser and Node using Express-like routes. (summary from the issue)

### ICYMI

- [Managing your Node installation](https://maxrozen.com/managing-your-node-installation) — Max Rozen compares four ways to manage multiple Node versions instead of installing them by hand. (summary from the issue)
- [How to build a secure API gateway in Node.js](https://snyk.io/blog/how-to-build-secure-api-gateway-node-js/) — Florian Rappl builds a secure API gateway on top of Express. (summary from the issue)
- [Node.js multithreading with worker threads](https://snyk.io/blog/node-js-multithreading-with-worker-threads/) — James Walker introduces `worker_threads` for CPU-bound work. (summary from the issue)
- [4 common mistakes made by Node.js developers](https://amplication.com/blog/4-common-mistakes-made-by-nodejs-developers) — Ariel Weinberger lists four frequent mistakes in Node codebases. (summary from the issue)

## Packages and tools

- [Nut.js](https://github.com/nut-tree/nut.js) — Desktop automation (keyboard, mouse, image search) from Node; 3.0 released. · area: utilities
- [Temporal](https://temporal.io/) — Durable execution platform for coordinating workflows. · area: messaging-queues
- [Node.js](https://nodejs.org/) — Runtime; 19.5.0 is a small fixes release. · area: runtime
- [Deno](https://deno.com/) — JavaScript runtime; 1.30 supports importing Node built-in modules. · area: runtime
- [Eleventy](https://www.11ty.dev/) — Static site generator; 2.0 beta released. · area: frontend-ui
- [Prisma](https://www.npmjs.com/package/prisma) — ORM the "you might not need an ORM" author moved away from. · area: databases-orms
- [Opossum](https://github.com/nodeshift/opossum) — Circuit breaker for async functions; 7.1 released. · area: http-networking
- [s3fs](https://github.com/cyclic-software/s3fs) — fs-compatible API backed by AWS S3. · area: devops-infra
- [Jazzer.js](https://github.com/CodeIntelligenceTesting/jazzer.js) — Coverage-guided fuzzing for Node; 1.2 adds libFuzzer fork mode. · area: testing
- [Modern Errors](https://github.com/ehmicky/modern-errors) — Plugin-based error class creation and wrapping. · area: utilities
- [msw](https://github.com/mswjs/msw) — Mock Service Worker, request interception for API mocking; 1.0 released. · area: testing
- [Mongoose](https://mongoosejs.com/) — MongoDB object modeling; 6.9 released. · area: databases-orms
- [Haraka](https://github.com/haraka/Haraka) — Extensible SMTP server; 3.0.1 released. · area: messaging-queues
- [Nave](https://github.com/isaacs/nave) — Virtual environments for Node versions; 3.5 released. · area: cli-terminal
- [rimraf](https://github.com/isaacs/rimraf) — Recursive `rm -rf` for Node; 4.1.2 released. · area: utilities
- [Fastify](https://github.com/fastify/fastify) — Fast, low-overhead web framework; 4.12 released. · area: web-frameworks
- [Strapi](https://github.com/strapi/strapi) — Node-powered headless CMS; 4.6 released. · area: web-frameworks
- [node-redis](https://github.com/redis/node-redis) — Redis client; 4.6 released. · area: databases-orms
- [node-usb](https://github.com/node-usb/node-usb) — USB device access from Node; 2.7 released. · area: utilities

## Worth learning next

- Durable execution and workflow engines (Temporal) versus queues plus state tables for long-running backend processes.
- Circuit breakers and timeouts around downstream calls in Node services (Opossum).

## Source

- Issue on the web: https://nodeweekly.com/issues/471
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/185ef67868ca2852)
