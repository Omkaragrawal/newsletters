---
title: "Node Weekly #644: The NodeConf EU 2026 talks are online"
source: "Node Weekly"
date: 2026-10-15
topic: nodejs
tags: [node-weekly, nodejs-releases, aws-lambda, websockets, performance]
link: "https://nodeweekly.com/issues/644"
gmail_thread: "1a140044c64bdc46"
---

## Summary

This issue leads with the NodeConf EU 2026 talk recordings, which cover Node's new FFI support, WebAssembly via Emscripten, V8 heap management and performance profiling. Release news includes Node 26.12 (Current), where config files for runtime, test, watch and permission settings are now stable, and Node 24.22 (LTS), which brings `util.throttle` and `util.debounce`. Security releases for the 26, 24 and 22 lines are scheduled with at least one high-severity fix; Node 24 moves to maintenance and Node 26 becomes active LTS later in October. Other items include Deno joining Cloudflare, AWS Lambda Web Functions for running ordinary HTTP frameworks on Lambda, a WebSocket server benchmark across runtimes, and library updates such as Express 5.3 and p-queue 10.

## Key takeaways

- Node 26 becomes the active LTS line at the end of October and Node 24 goes to maintenance, so plan production upgrades around that.
- A security release across 26.x, 24.x and 22.x was announced with at least one high-severity issue; schedule patching rather than waiting.
- Node config files are stable in 26.12 and can hold runtime, test, watch and permission settings in one place instead of long CLI flags.
- AWS Lambda Web Functions let Express, Fastify or Hono apps run on Lambda without rewriting them around an event handler.
- In a WebSocket benchmark, Node 26 with uWebSockets.js came close to C-level latency, ahead of Bun and Deno.
- Upgrading from Zod 3 to Zod 4 cut CPU use by up to 31% for one team, a reminder that validation libraries can be a hot path.
- p-queue 10 now runs tasks in the caller's AsyncLocalStorage context, which helps keep request context in concurrency-limited work.

## Links

### Featured

- [Skia Canvas 4.0: A Fast Canvas Environment for Node](https://skia-canvas.org/) — Project site for a Canvas API implementation for Node built on Google's Skia engine, with GPU acceleration and output to image files or a live native window.
- [Skia Canvas v4.0 release notes](https://github.com/samizdatco/skia-canvas/releases/tag/v4.0.0) — The 4.0 release, which the issue describes as faster and lighter and able to load PDF files natively.
- [Skia Canvas GitHub repo](https://github.com/samizdatco/skia-canvas) — Source code for the library.
- [The NodeConf EU 2026 Talks](https://www.youtube.com/playlist?list=PLHJJhUxJCR0c) — YouTube playlist with the 24 recorded talks from NodeConf EU 2026.
- [NodeConf EU](https://nodeconf.eu/) — Conference site; it now announces the 2027 edition in Bologna (14-15 September) and points to the 2026 talks on YouTube.
- [FFI: Crossing the Native Boundary in Node.js](https://www.youtube.com/watch?v=rxUVWkBjXGI) — Paolo Insogna on how `node:ffi` reached Node core, how to load native libraries and declare function types, and the memory-management risks of calling native code synchronously.
- [Improving the capabilities of Emscripten, WebAssembly and Rust](https://www.youtube.com/watch?v=nNlqco5xd20) — Guy Bedford on Cloudflare's Rust Workers, better async and I/O interop between Rust/Wasm and JavaScript, and real TCP/UDP sockets for Wasm apps.
- [Overview of V8 heap management](https://www.youtube.com/watch?v=dYvGvWPcEYk) — Caio Lima walks through V8's heap spaces, the scavenger and compacting collectors, and linear allocation buffers.
- [Next-Gen Flame Graphs: Making Node.js Performance Profiling Actually Work](https://www.youtube.com/watch?v=bn78fDj2tWc) — Matteo Collina shows a zero-config profiler that produces flame graphs with low overhead and a WebGL React viewer for large profiles, aimed at production use.

### In brief

- [Deno is joining Cloudflare](https://deno.com/blog/cloudflare) — Deno's team explains the move: the Deno runtime gets a year of support, Deno Deploy shuts down after six months, and the team will work on Cloudflare's programming model.
- [celld](https://celld.dev/) — Now redirects to the workerd site, which presents workerd as a self-hostable runtime for Workers and distributed Durable Objects backed by a shared object-store bucket.
- [Node.js v26.12.0 (Current)](https://nodejs.org/en/blog/release/v26.12.0) — Release notes for 26.12.0, including new WebSocket mask helpers in `http` and many dependency and performance updates.
- [Node.js configuration files (`--config-file`)](https://nodejs.org/docs/v26.12.0/api/cli.html#--config-filepath---config-file) — CLI docs section on loading runtime, test, watch and permission settings from a JSON config file instead of flags.
- [Node.js v24.22.0 (LTS)](https://nodejs.org/en/blog/release/v24.22.0) — LTS release notes, with new crypto APIs such as `crypto.parsePKCS12()` and the backported util helpers.
- [`util.throttle`](https://nodejs.org/docs/v24.22.0/api/util.html#utilthrottlefn-limit-interval-options) — Docs for the built-in throttle helper in `node:util`, which limits how often a function can run.
- [`util.debounce`](https://nodejs.org/docs/v24.22.0/api/util.html#utildebouncefn-wait-options) — Docs for the built-in debounce helper in `node:util`, which delays a call until input has paused.
- [October 2026 security releases](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases) — Advisory for the 26.x, 24.x and 22.x releases, covering DNS and TLS hostname validation bugs and an out-of-bounds write in the Brotli decoder.

### Articles

- [Using AWS Lambda Web Functions for Deploying Node Apps](https://aws.amazon.com/blogs/compute/exploring-aws-lambda-web-functions-for-building-web-applications/) — AWS Compute blog walkthrough of deploying a plain Node web server as a Lambda Web Function, with multi-concurrent execution, active-CPU billing and an SSE example.
- [Announcing AWS Lambda Web Functions](https://aws.amazon.com/blogs/aws/announcing-aws-lambda-web-functions-for-fast-consistent-web-app-performance-anywhere/) — Launch post for the new Lambda function type that runs HTTP frameworks natively, with CloudFront-based global distribution.
- [WebSocket Servers in JavaScript: Node.js vs Bun vs Deno](https://lemire.me/blog/2026/10/10/websocket-servers-in-javascript-node-js-bun-and-deno-in-2026/) — Daniel Lemire's ping-pong benchmark with C clients: Node with uWebSockets.js led at about 49k round trips per second, ahead of Deno and Bun, and Node also led with the `ws` package.
- [Zod 4 Got Rid of a Bunch of CPUs for Us](https://trigger.dev/blog/zod-4-got-rid-of-a-bunch-of-cpus-for-us) — Trigger.dev reports roughly a third less worker CPU, higher batch throughput and lower trigger latency after moving from Zod 3 to Zod 4 on a path doing about 98 million parses a day.
- [Fast Node.js is Mostly About Doing Less](https://www.thenodebook.com/blog/fast-nodejs-doing-less) — Five rewrites of a link-preview endpoint: URL normalisation, an LRU cache, caching the promise to avoid a cache stampede, fetch timeouts and reading only up to the closing head tag.
- [The Disappointing Death of Deno](https://brettcodes.com/the-disappointing-death-of-deno/) — An opinion piece by Brett Chalupa reacting to Deno's wind-down; the page now returns 404. (not read: failed)

### Code and tools

- [TanStack Start 1.0](https://tanstack.com/blog/tanstack-start-1-0) — Announcement that the full-stack React/Solid framework is stable, with type-safe routing, full-stack middleware and server functions, already used in production during beta.
- [TanStack Start vs Next.js vs React Router](https://tanstack.com/start/latest/docs/framework/react/comparison) — Comparison table of rendering, server APIs, caching, forms and deployment across the three frameworks, with advice on when to pick each.
- [ImapKit](https://imapkit.com/) — A scriptable in-memory IMAP4rev1/rev2 server with 50+ extensions, a control API and scripted faults for testing mail clients.
- [Express 5.3 release](https://github.com/expressjs/express/releases/tag/v5.3.0) — Express 5.3 brings many bug fixes and minor improvements, some security related, but no major features.
- [caniname](https://www.bram.us/2026/10/08/caniname-cli-tool-to-check-project-name-availability/) — Bramus introduces a CLI, runnable with npx, that checks whether a name is free on npm and as a Netlify subdomain, built so other sources can be added.
- [fast-cli](https://github.com/sindresorhus/fast-cli) — Repo for the CLI that measures download and upload speed using fast.com; version 6.0 per the issue.
- [p-queue](https://github.com/sindresorhus/p-queue) — Repo for the promise queue with concurrency control and rate limiting.
- [p-queue v10.0.0 release](https://github.com/sindresorhus/p-queue/releases/tag/v10.0.0) — v10 drops all dependencies, makes the queue an `EventTarget` and runs tasks in the caller's `AsyncLocalStorage` context.
- [actions/setup-node v7.1.0 release](https://github.com/actions/setup-node/releases/tag/v7.1.0) — Release of GitHub's official action for installing Node in CI.
- [setup-node PR #1421: read Node version from mise.toml](https://github.com/actions/setup-node/pull/1421) — The PR lets setup-node take the Node version from a mise.toml file, so projects using mise need no separate .node-version file.
- [Happy DOM](https://github.com/capricorn86/happy-dom) — Repo for the headless browser implementation in JavaScript used for testing.
- [Happy DOM v21.0.0 release](https://github.com/capricorn86/happy-dom/releases/tag/v21.0.0) — v21 stops loading external stylesheets and iframes by default.
- [p-map](https://github.com/sindresorhus/p-map) — Repo for the library that maps over promises with a concurrency limit.
- [p-map v7.1.0 release](https://github.com/sindresorhus/p-map/releases/tag/v7.1.0) — Adds `pMapSettled`, keyed variants for objects and Maps, and `pMapStop` to end early.
- [RandExp.js](https://github.com/fent/randexp.js) — Repo for the library that generates random strings matching a regular expression; version 0.6 per the issue.
- [node-oracledb](https://github.com/oracle/node-oracledb) — Repo for Oracle's official Node.js driver for Oracle Database; version 26.0 per the issue.

### Overheard

- [Ryan Dahl on Hacker News](https://news.ycombinator.com/item?id=50023277) — HN thread where Deno's creator explains the Cloudflare decision and his focus on new abstractions rather than reimplementing Node, with community worries about Deno's future.

## Packages and tools

- [skia-canvas](https://www.npmjs.com/package/skia-canvas) — Canvas API for Node built on Skia, GPU accelerated, renders to files or a native window; 4.0 is faster, lighter and loads PDFs natively. · area: utilities
- [Node.js](https://nodejs.org/) — The runtime; 26.12 makes config files stable and 24.22 LTS adds `util.throttle` and `util.debounce`. · area: runtime
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime whose team is joining Cloudflare; the runtime gets one more year of updates. · area: runtime
- [workerd](https://github.com/cloudflare/workerd) — Cloudflare's open source Workers runtime, which the Deno team will help extend (celld). · area: runtime
- [Bun](https://bun.sh/) — JavaScript runtime compared in the WebSocket benchmark. · area: runtime
- [AWS Lambda Web Functions](https://aws.amazon.com/lambda/) — New Lambda function type that runs standard HTTP frameworks without an event-handler rewrite. · area: devops-infra
- [uWebSockets.js](https://github.com/uNetworking/uWebSockets.js) — Fast WebSocket and HTTP server for Node, top of the WebSocket benchmark. · area: http-networking
- [ws](https://www.npmjs.com/package/ws) — The common WebSocket library for Node, also measured in the benchmark. · area: http-networking
- [zod](https://www.npmjs.com/package/zod) — TypeScript-first schema validation; Zod 4 cut CPU use sharply for Trigger.dev. · area: data-validation
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack framework for React and Solid, now 1.0 with typed server functions and streaming SSR. · area: web-frameworks
- [ImapKit](https://imapkit.com/) — Embeddable, scriptable IMAP server for testing email clients, with a REST control API. · area: testing
- [express](https://www.npmjs.com/package/express) — Node web framework; 5.3 is a bug-fix and security-hardening release. · area: web-frameworks
- [caniname](https://www.npmjs.com/package/caniname) — CLI that checks project name availability on npm and Netlify. · area: cli-terminal
- [fast-cli](https://www.npmjs.com/package/fast-cli) — Internet speed test from the terminal; 6.0 released. · area: cli-terminal
- [p-queue](https://www.npmjs.com/package/p-queue) — Promise queue with concurrency and rate limits; 10.0 has zero dependencies, is an EventTarget and preserves AsyncLocalStorage context. · area: utilities
- [actions/setup-node](https://github.com/actions/setup-node) — GitHub Action to install Node in CI; 7.1 reads the Node version from mise.toml. · area: devops-infra
- [happy-dom](https://www.npmjs.com/package/happy-dom) — Headless DOM implementation for tests; 21.0 disables external stylesheet and iframe loading by default. · area: testing
- [p-map](https://www.npmjs.com/package/p-map) — Concurrent promise mapping; 7.1 adds pMapSettled, keyed variants and pMapStop. · area: utilities
- [randexp](https://www.npmjs.com/package/randexp) — Generates random strings that match a regex; 0.6 released. · area: testing
- [oracledb](https://www.npmjs.com/package/oracledb) — Oracle's official Oracle Database driver for Node; 26.0 released. · area: databases-orms
- [Emscripten](https://emscripten.org/) — Toolchain for compiling C/C++ to WebAssembly, topic of a NodeConf EU talk. · area: build-tooling
- [Next.js](https://www.npmjs.com/package/next) — React framework used as the comparison point for TanStack Start. · area: web-frameworks

## Worth learning next

- Try the Node config file and the permission model on a backend service before moving it to Node 26 LTS.
- Compare AWS Lambda Web Functions with running the same Express app in a container on ECS or Kubernetes, looking at cold starts and cost.
- Watch the NodeConf EU talks on V8 heap management and profiling to get better at diagnosing memory and CPU issues in Node services.

## Source

- Issue on the web: https://nodeweekly.com/issues/644
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a140044c64bdc46)
