---
title: "22 Node, Bun and Deno stacks benchmarked"
source: "Node Weekly"
date: 2026-11-12
topic: nodejs
tags: [node-weekly, nodejs-releases, security-releases, supply-chain-security, worker-threads]
link: "https://nodeweekly.com/issues/647"
gmail_thread: "1a1d06ca4b5e348a"
---

## Summary

Node Weekly #647 leads with an experimental "green threads" PR for Node, a batch of high-severity security releases, and a tour of Node.js 27 (alpha). It also covers X rebuilding its web app on Fastify and Node 26, a malicious npm release published through trusted publishing with valid provenance, AWS's official local emulator, and a benchmark of the same Postgres-backed API across Node, Bun and Deno frameworks.

## Key takeaways

- Upgrade now: Node v26.13.1, v24.22.3 and v22.23.5 fix many HTTP/2 and TLS bugs plus zlib and permission-model issues (seven high severity); the worst lets a remote client read memory belonging to other connections. Several were found with AI assistance.
- Experimental lightweight workers share a small OS thread pool with one V8 isolate each (no Node APIs): ~1 GB for a thousand vs ~6.7 GB for regular worker threads.
- Node 27 alpha brings iterator helpers, a promise-based `node:net/promises`, an unflagged virtual file system and breaking changes to prepare for; browser-style Web Workers are enabled by default on main, and a built-in `node:yaml` is proposed.
- Provenance is not proof of safety: the bee-js compromise shipped a backdoored version via a hijacked trusted-publishing pipeline with valid provenance.
- X consolidated three servers into one Fastify + Platformatic Watt service using worker threads on Node 26, and had to fix event-loop stalls in its streaming architecture.
- In a cross-runtime benchmark of the same app, runtime choice (Node vs Bun vs Deno) mattered more than framework choice. Also notable: AWS's official local emulator for SDK/CLI testing, and Postgres.js 4.1 adds `sql.batch()` and `query_timeout`.

## Links

### Featured

- [An Experimental 'Green Threads' Implementation for Node](https://github.com/nodejs/node/pull/67288) — A draft PR from James Snell adding an experimental `node:green_threads` module behind `--experimental-green-threads`, where each thread gets its own V8 isolate with no Node APIs and many share a pool of 8 OS threads. It targets multi-tenant hosting and untrusted plugins, trading single-message speed for much lower memory and startup cost than worker threads.
- [This Week's Node.js Security Releases](https://nodejs.org/en/blog/vulnerability/november-2026-security-releases) — The November 11 security advisory for the 22.x, 24.x and 26.x lines, covering several high-severity HTTP/2 and TLS issues that can expose memory, crash processes through uncaught exceptions or leak server memory. Every active release line should upgrade.
- [Node v26.13.1](https://nodejs.org/en/blog/release/v26.13.1) — The security release for the Current line, which also picks up the latest Undici fixes.
- [Node v24.22.3](https://nodejs.org/en/blog/release/v24.22.3) — The security release for the Active LTS line, also with the Undici fixes.
- [Node v22.23.5](https://nodejs.org/en/blog/release/v22.23.5) — The security release for the Maintenance LTS line.
- [Undici 8.12.4 release](https://github.com/nodejs/undici/releases/tag/v8.12.4) — Last week's Undici security fixes, now bundled into Node 26 and 24.
- [What's New in Node.js 27](https://nodejsdesignpatterns.com/blog/whats-new-in-nodejs-27/) — Luciano Mammino walks through the Node 27 alpha with examples: V8 15.6 iterator methods such as `zip()` and `zipKeyed()`, `Math.sumPrecise()`, the async-iterable `node:net/promises` server, an unflagged `node:vfs`, and a 4 GB default heap on mid-sized machines.
- [Node.js 27 breaking changes](https://nodejsdesignpatterns.com/blog/whats-new-in-nodejs-27/#heads-up-nodejs-27-breaking-changes) — The section of the same article that lists what to prepare for before upgrading to 27.

### In brief

- [PR: enable the Web Worker API by default](https://github.com/nodejs/node/pull/65323) — Turns on browser-style Web Workers by default in Node; at the time it was read, reviewers were asking for a regression test and doc updates before landing.
- [Val Town is winding down](https://blog.val.town/winding-down) — Val Town says it can't compete in cloud hosting and is closing: signups end November 10, 2026, it goes read-only on December 10, services stop on January 10, 2027, and the code is to be open-sourced in February 2027.
- [I was a fan of Deno's security model](https://macwright.com/2026/11/09/deno-security-model) — Tom MacWright looks back on running Val Town on Deno, saying its sandbox and permission flags held up well even as Deno moved toward Node compatibility, and argues for runtime-level permissions alongside OS-level isolation.
- [Introducing Netlify Server](https://www.netlify.com/blog/introducing-netlify-server/) — Netlify's early-access, long-running Node backend for WebSockets, in-memory state and AI agents, working with Express, Hono and Fastify, with charges starting in December 2026 or January 2027 depending on the account.
- [PR: built-in `node:yaml` module](https://github.com/nodejs/node/pull/67157) — An open PR adding an experimental, parse-only `node:yaml` behind `--experimental-yaml`, with a new YAML 1.2 parser that passes nearly all of the official test suite; its name and placement are still being discussed.
- [State of JavaScript 2026 survey](https://survey.devographics.com/en-US/survey/state-of-js/2026) — The annual survey of which JavaScript features and tools developers know and use; it has since closed (December 5, 2026), with results to follow.

### Articles

- [How X is Rebuilding Its Web App on Fastify and Node 26](https://blog.x.com/en/engineering/rebuilding-the-global-town-square-from-scratch) — Yagiz Nizipli explains how X merged three servers into one for users, crawlers and link previews, built with Vite, React, Fastify and GraphQL, cutting time to the first post from over 22 seconds to about 2.7, and rolling it out country by country.
- [A Malicious npm Release, Published via Trusted Publishing](https://socket.dev/blog/bee-js-compromise) — Socket details how compromised maintainer accounts were used to push backdoored `@ethersphere/bee-js` 13.3.0 and Swarm Desktop 0.56.2 through the real release pipeline, reusing the SleepyDuck campaign's C2 infrastructure, and what affected users should do.
- [Your JS Error Is Lying to You](https://blog.gaborkoos.com/posts/2026-11-12-Your-JS-Error-Is-Lying-to-You/) — Gábor Koós follows an `Error` from creation to log line, showing why non-enumerable fields serialise as `{}`, how stacks and missing `cause` chains lose context, and how runtimes and loggers like Pino and Winston differ.

### Code and tools

- [forges](https://forges.link/) — Daniel Roe's single typed TypeScript client for issues, pull requests, notifications, checks and webhooks across GitHub, GitLab, Codeberg and other forges, with declared capabilities per provider, verified webhooks and in-memory fakes for offline tests.
- [AWS Emulator](https://github.com/aws/aws-emulator) — An official local emulator of AWS APIs written in Rust, so SDK and CLI calls can be tested without an account; it runs as a process, in Docker or embedded in Rust tests.
- [Better feedback for building with agents](https://aws.amazon.com/blogs/aws-insights/better-feedback-for-building-with-agents/) — AWS's launch post, which pitches the emulator as fast, free feedback for coding agents and for agent evaluation and training.
- [How we built the agents that built AWS Emulator](https://www.aboutamazon.com/news/aws/how-autonomous-ai-agents-built-aws-emulator) — Amazon describes how teams of autonomous agents that write tests, find issues and fix code produced the emulator, with guardrails around that loop.
- [chrome-capture](https://github.com/paulirish/chrome-capture) — Paul Irish's tool that records a Chrome tab at 60 to 120 fps into an AV1 MP4 using Chrome's own recording API, from `npx` or from Playwright, Puppeteer or raw CDP.
- [Playwright 1.65 release](https://github.com/microsoft/playwright/releases/tag/v1.65.0) — The test runner can now run under Bun with some caveats, and there are a few possibly breaking changes.
- [vlt 1.7](https://vlt.io/blog/vlt-1-7) — Adds `vlt deploy` to copy a workspace and its production dependencies into a standalone folder, `vlt update <pkg>` for single packages, and git dependencies pinned to a commit.
- [Postgres.js 4.1 release](https://github.com/porsager/postgres/releases/tag/v4.1.0) — Adds `sql.batch()` and a `query_timeout` option and restores Node 18 support.
- [Postgres.js 4.0 release](https://github.com/porsager/postgres/releases/tag/v4.0.0) — The earlier ground-up rewrite that 4.1 builds on.

### 22 JavaScript stack combos benchmarked

- [I Tested Every JavaScript Runtime](https://www.youtube.com/watch?v=zDw_DxM5GlI) — Arjay McCandless builds the same 19-endpoint, Postgres-backed API 22 ways on Node, Bun and Deno and load-tests each; Bun stacks such as Elysia and Hono handle the most users, Fastify beats Express on Node, and HTTP/2 didn't help this workload.
- [js-runtimes-benchmark](https://github.com/arjaythedev/js-runtimes-benchmark) — The code and full results, run on one 8-core server, where runtime choice mattered more than framework choice.

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; v26.13.1, v24.22.3 and v22.23.5 fix HTTP/2, TLS, zlib and permission-model flaws, and green threads, Web Workers by default and node:yaml are in the works. · area: runtime
- [undici](https://www.npmjs.com/package/undici) — Node's HTTP client; 8.12.4 security fixes now ship in Node 26 and 24. · area: http-networking
- [Deno](https://deno.com/) — Runtime whose permission sandbox Val Town relied on. · area: runtime
- [Val Town](https://www.val.town/) — Hosted JavaScript function platform that is shutting down and will be open-sourced. · area: devops-infra
- [Netlify Server](https://www.netlify.com/blog/introducing-netlify-server/) — Long-running Node backend on Netlify for WebSockets and in-memory state, in early access. · area: devops-infra
- [fastify](https://www.npmjs.com/package/fastify) — Web framework that X now uses for its rebuilt web app. · area: web-frameworks
- [@platformatic/watt](https://www.npmjs.com/package/@platformatic/watt) — Platformatic's application server that runs services in worker threads, used by X. · area: web-frameworks
- [@ethersphere/bee-js](https://www.npmjs.com/package/@ethersphere/bee-js) — Swarm client library; version 13.3.0 was a malicious release, so remove it and rotate credentials. · area: security
- [forges](https://forges.link/) — One typed client for GitHub, GitLab, Codeberg and other forges. · area: utilities
- [AWS Emulator](https://github.com/aws/aws-emulator) — Official local emulator for AWS APIs for SDK and CLI testing. · area: devops-infra
- [chrome-capture](https://www.npmjs.com/package/chrome-capture) — Records a Chrome tab to MP4 without ffmpeg. · area: testing
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation and test runner; 1.65 can run under Bun. · area: testing
- [vlt](https://www.npmjs.com/package/vlt) — Package manager; 1.7 adds vlt deploy and commit-pinned git dependencies. · area: build-tooling
- [postgres](https://www.npmjs.com/package/postgres) — Postgres.js client; 4.1 adds sql.batch(), query_timeout and Node 18 support. · area: databases-orms
- [Bun](https://bun.sh/) — Runtime whose stacks topped the cross-runtime API benchmark. · area: runtime
- [hono](https://www.npmjs.com/package/hono) — Multi-runtime web framework that did well in the benchmark. · area: web-frameworks
- [elysia](https://www.npmjs.com/package/elysia) — Bun-first web framework that led the benchmark. · area: web-frameworks
- [express](https://www.npmjs.com/package/express) — Web framework used as a Node baseline in the benchmark. · area: web-frameworks
- [pino](https://www.npmjs.com/package/pino) — Structured logger whose error serialisation the error article examines. · area: observability
- [winston](https://www.npmjs.com/package/winston) — Logger also covered in the error-logging article. · area: observability

## Worth learning next

- Hardening npm publishing and consumption beyond provenance (lockfile review, install-script policies, release-pipeline access).
- Diagnosing event-loop stalls and using worker threads for CPU-bound work in Node.js services.

## Source

- Issue on the web: https://nodeweekly.com/issues/647
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d06ca4b5e348a)
