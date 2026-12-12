---
title: "Node Weekly #648: Time-travel debugging for Node"
source: "Node Weekly"
date: 2026-11-19
topic: nodejs
tags: [nodejs, express, observability, npm, security]
link: "https://nodeweekly.com/issues/648"
gmail_thread: "1a1f4646e48f5cfc"
---

## Summary

A Node.js ecosystem roundup covering agent skills that teach coding agents modern Node APIs, Express 5's built-in tracing channels, a faster public npm mirror, green threads in Node, and Replay's time-travel debugging build. It also flags several operational items worth checking on production servers.

## Key takeaways

- Express 5's router now publishes diagnostics_channel TracingChannel events for middleware and handlers, so APMs can get timings and errors without monkey patching; OpenTelemetry JS SDK 3.0 requires Node 22.15+ and makes logs stable.
- Node 24.18's larger default Buffer.poolSize caused steady memory growth on long-lived HTTP servers; setting it back to 8192 fixed it.
- TLS 1.2 renegotiation is being deprecated and will be off by default in Node 27 (opt-in via allowRenegotiation).
- An experimental node:green_threads module is proposed; there's also a proposal for a node:json module exposing the bundled simdjson.
- "Agent skills" can teach coding agents newer Node features (node:sqlite, permission model, test runner) that LLMs tend to miss.
- ws 8.23 fixes a ping-flood memory-exhaustion vulnerability; secretlint can catch credentials before agents commit them.

## Links

### Featured

- [node-skills: Teach Your Coding Agent About Modern Node.js](https://github.com/jasnell/node-skills) — James Snell's MIT-licensed set of agent skills that tell coding agents about Node.js features added after their training data (changes since Node 24 LTS). Works with Claude Code and opencode.
- [vlt Opens Its npm Mirror to Everyone](https://www.vlt.io/blog/free-public-npm-mirror) — vlt now serves its npm registry mirror to anyone with no account or token, within fair-use limits. You point npm, pnpm, Yarn, Bun or Deno at it with one config flag, and it strips auth headers so stale CI tokens do not break installs.
- [vlt serves much less metadata](https://www.vlt.io/blog/registry-metadata-70-percent-smaller) — Explains how vlt trims packuments (package metadata documents) so clean installs download about 70% less metadata than from npmjs.org. Benchmarks show median install times dropping 20 to 70% across package managers.
- [pnpm 12.22](https://github.com/pnpm/pnpm/releases/tag/v12.22.0) — Security fix: after the default or a scoped registry changed, installs could skip minimumReleaseAge and trustPolicy checks against the new registry; pnpm now re-verifies lockfile resolutions. Also adds a globalPackagesConfig section for settings that apply only to global packages.

### In brief

- [Proposal: a node:json module](https://github.com/nodejs/node/issues/67504) — Daniel Lemire proposes an experimental, flagged `node:json` module built on the bundled simdjson. It would offer lazy read-only views over JSON and a schema-driven `decode()` that skips undeclared fields, which beats `JSON.parse()` for partial reads.
- [OpenJS Ad Network](https://openjsf.org/blog/introducing-the-openjs-ad-network) — The OpenJS Foundation launched an opt-in, privacy-focused ad program with no behavioural targeting. Participating project sites such as Node.js, Express and jQuery share the revenue to fund maintenance.
- [Steady memory growth traced to Buffer.poolSize](https://github.com/nodejs/node/issues/67235) — Node 24.18 raised the default `Buffer.poolSize` from 8 KiB to 64 KiB, and long-running HTTP servers saw off-heap memory keep growing because one long-lived slice keeps a whole pool block alive. Setting the pool size back to 8192 fixed it; the issue discusses reverting the default.
- [Deprecating TLS 1.2 renegotiation](https://github.com/nodejs/node/pull/67532) — The PR deprecates TLS 1.2 renegotiation (DEP0213) and adds an `allowRenegotiation` option to `tls.connect()` and `tls.createServer()`, still true by default. A pending-deprecation warning flags code that relies on it, ahead of turning it off by default in a future major.

### Articles and tutorials

- [Express is Now Observable by Design](https://expressjs.com/en/blog/2026-11-17-express-tracing-channels/) — Express's router now publishes an `express.router.request` TracingChannel for every middleware, route handler and param callback. APMs and your own code can subscribe for latency, errors and route patterns without monkey patching or access to the app instance.
- [TracingChannel (diagnostics_channel docs)](https://nodejs.org/api/diagnostics_channel.html#diagnostics-channel) — Node's reference for `node:diagnostics_channel`: named channels that modules publish diagnostics to, with `TracingChannel` for tracing sync and async calls with context. Publishers can check for subscribers first so unused instrumentation stays cheap.
- [OpenTelemetry's JavaScript SDK 3.0](https://opentelemetry.io/blog/2026/otel-js-sdk-3-0/) — The new major needs Node 22.15+, ships proper ESM and CommonJS exports, adds complex attribute support and makes the Logs signal stable by folding the logs API into `@opentelemetry/api`. Several deprecated packages were removed; a migration guide covers the breaking changes.
- [How Green Threads Would Work in Node](https://www.jasnell.me/posts/green-threads-in-node) — James Snell explains the experimental `node:green_threads` design: each green thread gets its own V8 isolate and heap but shares a small pool of OS threads. They start fast and suit multi-tenant or untrusted code, but have no Node APIs, no preemption or debugger, and use more memory than `vm` contexts.
- [James's PR adding node:green_threads](https://github.com/nodejs/node/pull/67288) — Draft PR adding the flagged `GreenThread` API with CPU and memory limits, messaging, RPC and ES module support, aimed at running many small pieces of untrusted code more cheaply than worker threads.
- [Why Resend Moved Its Email API from Node to Go](https://resend.com/blog/migrating-our-email-api-to-go) — Resend rewrote its core email API in Go over seven weeks and 140 PRs, using a comparison harness to keep responses identical. The Go service uses about 62% less CPU, halves median latency on POST /emails and needs far less memory per task.
- [Profiling a Node Site Build: Event Loop Utilization per Phase](https://marisstella.app/writing/the-idle-time-was-a-missing-cache/) — A CPU profile said a 4,500-page site build was idle 57% of the time; timing each phase showed that was a missing share-card cache. Async zlib, fixing a blocking Python step and a cheaper regex then cut a few more seconds.
- [Every Security Weakness Matters When Vulnerability Chaining Is King](https://lirantal.com/blog/every-security-weakness-matters-vulnerability-chaining) — Liran Tal shows how low-severity issues like restricted SSRF and CRLF injection chain into remote code execution. He argues for prioritising findings by the attack paths they enable and verifying that fixes really break the chain.
- [Load Testing an Express App on Node 26, Bun 1.4 and Deno 2.9](https://huseyinbabal.dev/posts/node-bun-deno-express-load-test/) — The same Express 5 API and node_modules run under each runtime with k6 tests. Bun led on throughput and latency (up to about 63% more requests than Node without a database) with lower memory; scripts and raw results are public.

### Code and tools

- [Replay Node 26: Time-Travel Debugging for Node](https://replay.io/blog/replay-node-26) — Replay's recording Node build is now based on Node 26.13.1. You record a script or server (the post uses a Next.js production server) with `replay-node`, then inspect values after the fact, including through Replay's MCP server for agents; Linux x86-64 only.
- [Secretlint 14](https://github.com/secretlint/secretlint/releases/tag/v14.0.0) — The secret-scanning linter is 7 to 24 times faster on large repos, has far fewer dependencies, bundles the official rules in the main package and runs the recommended rules when no config exists.
- [Secretlint homepage](https://secretlint.github.io/) — Project site with the one-command `npx` quick start for scanning a repo for API keys and tokens.
- [npkill 1.0: Not Just for node_modules Any More](https://zaldih.com/en/post/npkill-1-0-0/) — npkill now finds caches and build artefacts from about 20 ecosystems (Python, Rust, Java, Next.js and more) using profiles. It adds multi-select deletion, filters, custom profiles in `.npkillrc` and a JSON output mode for scripts.
- [BrowserPod 4.0: Run Node and pnpm Inside a Browser Tab](https://browserpod.io/blog/browserpod-40/) — BrowserPod, a WebAssembly microVM that runs a Linux-like environment in the browser, is now free under a community licence with no account or API key. v4 adds a fetch network, TCP via BrowserPod Edge, SSH and pnpm 12.
- [Try BrowserPod on a Vite project](https://browsercode.io/ide?framework=vite) — BrowserCode, a free no-login playground built on BrowserPod, opened on a Vite template so you can run a framework project in a tab.
- [Node.js 27.0 Alpha 0.1](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.1.0) — Alpha release adding `subprocess.timedOut`, X.509 additions in `node:crypto` and coalescing of identical concurrent DNS lookups, plus dependency updates.
- [subprocess.timedOut commit](https://github.com/nodejs/node/commit/33d4e6c73a) — Adds a `timedOut` flag on child processes so callers of `spawn()`, `exec()`, `execFile()` or `fork()` can tell the kill signal came from the timeout option.
- [Node.js 27.0 Alpha 0.1.1](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.1.1) — Follow-up alpha whose main change is a notarized `node` binary in the macOS tarballs, plus build, V8 and test fixes.
- [Mediabunny 1.66](https://github.com/Vanilagy/mediabunny/releases/tag/v1.66.0) — Release of the TypeScript media toolkit for reading, writing and converting audio and video, with many fixes from an audit.
- [A long AI-assisted audit](https://github.com/Vanilagy/mediabunny/pull/636) — The "bug fix mania" PR behind 1.66: 61 commits fixing track ID uniqueness in Matroska and bugs across WAVE, MP4, MP3 and streaming code, plus memory and error-handling improvements.
- [ws 8.23](https://github.com/websockets/ws/releases/tag/8.23.0) — Fixes a memory exhaustion vulnerability caused by flooding a connection with pings (newsletter blurb).
- [semantic-release 26](https://github.com/semantic-release/semantic-release/releases/tag/v26.0.0) — New major of the automated versioning and publishing tool; requires Node 26.13+ and bundles npm 12 (newsletter blurb).
- [semantic-release homepage](https://semantic-release.org/) — Project site for semantic-release (newsletter blurb).
- [nano-spawn 3.0](https://github.com/sindresorhus/nano-spawn/releases/tag/v3.0.0) — New major of Sindre Sorhus's tiny child-process wrapper; now needs Node 22 (newsletter blurb).
- [quick-lru 8.0](https://github.com/sindresorhus/quick-lru/releases/tag/v8.0.0) — New major of the small LRU cache; now needs Node 22 (newsletter blurb).
- [debounce 4.0](https://github.com/sindresorhus/debounce/releases/tag/v4.0.0) — New major of the debounce utility; now needs Node 22 (newsletter blurb).
- [crypto-hash 5.0](https://github.com/sindresorhus/crypto-hash/releases/tag/v5.0.0) — New major of the hashing helper; now needs Node 22 (newsletter blurb).
- [nvm 0.41](https://github.com/nvm-sh/nvm/releases/tag/v0.41.0) — The Node version manager now understands Node's new alpha release channel (newsletter blurb).
- [onvif 1.1](https://agsh.github.io/onvif/) — Client library for ONVIF, the common control standard for IP cameras (newsletter blurb).

### Elsewhere in the ecosystem

- [e18e is tracking SSR performance across frameworks](https://frameworks.e18e.dev/) — The Framework Performance project measures dev-time costs (dependency counts, build times) and run-time costs (load, SSR throughput, Core Web Vitals) for Next.js, Nuxt, Astro, SvelteKit, TanStack Start and others, with results published as JSON.
- [Bun 1.4.5 is a security release](https://bun.com/blog/bun-v1.4.5) — Updates lsquic, c-ares, SQLite, llhttp and BoringSSL and fixes security issues in Bun's HTTP/3, TLS and DNS code, along with HTTP/3 stability and crypto bug fixes.
- [Text.js renders React apps inside the DevTools console](https://textjs.org/) — A React 19 framework whose apps render inside `console.log`, with routing, grid layout, keyboard input, charts, server-side rendering and its own tooling.
- [jQuery 4.1 and 3.8 are out](https://blog.jquery.com/2026/11/17/jquery-4-1-0-and-3-8-0-released-passing-the-torch/) — 4.1 adds `responseURL` on jqXHR, form-associated custom element support, CSS methods in XML documents and a selector ReDoS fix. 3.8 is the last 3.x feature release and mostly deprecates APIs removed in 4.0.

## Packages and tools

- [node-skills](https://github.com/jasnell/node-skills) — Agent skills that teach coding agents newer Node.js APIs (node:sqlite, node:ffi, permission model, test runner). · area: ai-llm
- [vlt](https://www.vlt.io) — npm-compatible package manager and registry; its public npm mirror is now free with no account or token. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — The default Node package manager CLI; can be pointed at the vlt mirror. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Fast disk-efficient package manager; 12.22 re-checks release-age and trust policies when the registry changes. · area: build-tooling
- [yarn](https://yarnpkg.com) — Alternative package manager that can also use the vlt mirror. · area: build-tooling
- [simdjson](https://github.com/simdjson/simdjson) — SIMD-accelerated JSON parser already bundled in Node; proposed basis for node:json. · area: utilities
- [express](https://www.npmjs.com/package/express) — Web framework; Express 5's router now publishes diagnostics_channel TracingChannel events. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Web framework mentioned as an OpenJS project funded by the new ad network. · area: web-frameworks
- [@opentelemetry/sdk-node](https://www.npmjs.com/package/@opentelemetry/sdk-node) — OpenTelemetry JS SDK; 3.0 needs Node 22.15+, ships ESM and CJS exports and makes logs stable. · area: observability
- [Replay Node](https://www.npmjs.com/package/@replayio/node) — Time-travel debugging build of Node 26 that records processes for later inspection; Linux x86-64 only. · area: observability
- [secretlint](https://www.npmjs.com/package/secretlint) — Linter that finds credentials in code; v14 is much faster and bundles the recommended rules. · area: security
- [npkill](https://www.npmjs.com/package/npkill) — CLI to find and delete node_modules and other build artefacts; 1.0 covers about 20 ecosystems. · area: cli-terminal
- [BrowserPod](https://browserpod.io) — WebAssembly microVM that runs Node, npm and pnpm in a browser tab; 4.0 is free to use. · area: runtime
- [Node.js 27 alpha](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.1.0) — Alpha channel of Node 27; adds X.509 additions in node:crypto and subprocess.timedOut. · area: runtime
- [mediabunny](https://www.npmjs.com/package/mediabunny) — Pure TypeScript toolkit for reading, writing and converting media files; 1.66 brings many audit fixes. · area: utilities
- [ws](https://www.npmjs.com/package/ws) — WebSocket client and server; 8.23 fixes a ping-flood memory exhaustion bug. · area: http-networking
- [semantic-release](https://www.npmjs.com/package/semantic-release) — Automated versioning and publishing; v26 needs Node 26.13+ and bundles npm 12. · area: build-tooling
- [nano-spawn](https://www.npmjs.com/package/nano-spawn) — Tiny promise-based child process runner; v3 needs Node 22. · area: utilities
- [quick-lru](https://www.npmjs.com/package/quick-lru) — Simple LRU cache; v8 needs Node 22. · area: utilities
- [debounce](https://www.npmjs.com/package/debounce) — Debounce function helper; v4 needs Node 22. · area: utilities
- [crypto-hash](https://www.npmjs.com/package/crypto-hash) — Fast hashing helpers using native crypto; v5 needs Node 22. · area: utilities
- [nvm](https://github.com/nvm-sh/nvm) — Node version manager; 0.41 supports the new alpha release channel. · area: cli-terminal
- [onvif](https://www.npmjs.com/package/onvif) — ONVIF client for controlling IP cameras; 1.1 release. · area: utilities
- [Bun](https://bun.com) — JavaScript runtime; 1.4.5 is a security release covering its Node API implementations. · area: runtime
- [Deno](https://deno.com) — JavaScript runtime compared with Node and Bun in the Express load test. · area: runtime
- [next](https://www.npmjs.com/package/next) — Next.js React framework, used in the Replay demo and tracked by e18e. · area: web-frameworks
- [nuxt](https://www.npmjs.com/package/nuxt) — Vue meta-framework tracked by e18e's SSR benchmarks. · area: web-frameworks
- [astro](https://www.npmjs.com/package/astro) — Content-focused web framework tracked by e18e. · area: web-frameworks
- [@sveltejs/kit](https://www.npmjs.com/package/@sveltejs/kit) — SvelteKit app framework tracked by e18e. · area: web-frameworks
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack framework tracked by e18e. · area: web-frameworks
- [Text.js](https://textjs.org) — React framework for apps that render inside the DevTools console. · area: frontend-ui
- [jquery](https://www.npmjs.com/package/jquery) — DOM library; 4.1 adds responseURL and custom element form support, 3.8 is the last 3.x feature release. · area: frontend-ui

## Worth learning next

- diagnostics_channel and TracingChannel for custom instrumentation in Node services.
- The Node.js permission model for limiting what dependencies and agents can do.

## Source

- Issue on the web: https://nodeweekly.com/issues/648
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f4646e48f5cfc)
