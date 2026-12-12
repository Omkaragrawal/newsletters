---
title: "Why Node's event loop monitor can miss a 3-second stall"
source: "Node Weekly"
date: 2026-12-03
topic: nodejs
tags: [nodejs, event-loop, observability, npm, security]
link: "https://nodeweekly.com/issues/650"
gmail_thread: "1a23c8a23344cf14"
---

## Summary

Node Weekly #650 leads with NestJS gaining a direct node:http adapter, npm's creator ending free fixes for tar 7, and a write-up showing that `monitorEventLoopDelay()` can badly under-report a long event loop block. It also flags upcoming security releases for all supported Node lines and several runtime and tooling releases worth tracking.

## Key takeaways

- NestJS can now run directly on `node:http` without Express, for up to roughly 50% more requests per second; it becomes the default in Nest 13.
- tar 8 ships dozens of security fixes that will not be backported to tar 7 (still bundled with npm); code that extracts third-party tarballs should migrate to tar 8.
- `monitorEventLoopDelay()` can report a p99 of about 11 ms (and sometimes miss the max) after a 3-second block because it does not correct for skipped samples; do not rely on it alone to detect stalls.
- Node 26.14 LTS adds `fs.mkstemp()` for atomic temp-file creation; security releases for 26.x, 24.x and 22.x (most severe rated HIGH) are due on or shortly after December 9.
- Import Text (`import ... with { type: 'text' }`) reached TC39 Stage 4 and is unflagged on Node's main branch.
- npm staged publishing now supports releasing a batch of related packages with a single 2FA approval.
- The cause of the under-reporting is coordinated omission; `createHistogram().recordCorrected(value, expectedInterval)` or a monitor that backfills missed samples gives honest percentiles.

## Links

### Featured

- [NestJS Can Now Run Directly on node:http](https://dev.to/nestjs/looking-for-an-express-alternative-nestjs-can-now-run-without-express-4533) — Since Nest 12.3 an opt-in `NodeAdapter` runs Nest on `node:http` with no Express underneath. In the author's benchmark it served about 55.6k req/s against 37.0k on Express, close to plain Fastify's 57.1k, and it becomes the default in Nest 13.
- [Nest](https://nestjs.com/) — Homepage of the modular TypeScript backend framework (newsletter blurb).
- [npm's Creator Says No Free Fixes for tar 7](https://github.com/isaacs/node-tar/issues/482) — Isaac Schlueter states that free support for older versions has ended, so the security fix will not be backported to tar 7.x. Users should move to v8, fork, or pay for an engagement.
- [tar 8 with dozens of security fixes](https://github.com/isaacs/node-tar/releases/tag/v8.0.0) — A ground-up API redesign: Node 22+, promises and web streams instead of callbacks and Node streams, no runtime dependencies, a `delete()` method, a browser-friendly `tar/core` entry and many extraction and parsing security fixes.
- [tar migration guide](https://github.com/isaacs/node-tar#migration-from-version-7) — README section with a v7 to v8 table: same command names and most options, but promises, separate sync functions and web streams, with Node 22 as the minimum.
- [Proposed npm migration to tar 8](https://github.com/npm/cli/issues/10404) — Asks npm, pacote, node-gyp and libnpmdiff to move to `tar@^8.0.5` because many tar advisories have no fix in 7.x, offering ready patches and a backport to npm v11.

### In brief

- [Node 26.14 (LTS)](https://nodejs.org/en/blog/release/v26.14.0) — Adds `fs.mkstemp()`, `subprocess.timedOut`, zlib crc32c, new test runner mock helpers and a flag to strip private modules, plus faster AbortSignal and many crypto, stream, SQLite and FFI fixes.
- [Node 24.23 (LTS)](https://nodejs.org/en/blog/release/v24.23.0) — Adds `Buffer.stringLength()`, `http.isValidHeaderName()` and `isValidHeaderValue()`, histogram diff and snapshot in perf_hooks and a coverage flag in the test runner; `process.ref` and `unref` leave experimental and Alpine moves to tier 2.
- [Security releases on or shortly after December 9](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases) — The advisory page (now updated with the shipped releases) lists 26.15.0, 24.24.0 and 22.24.0 fixing 17 vulnerabilities, four high. Highlights include an HTTP/2 `respondWithFD()` use-after-free, a TLS renegotiation certificate flaw, an IPv6 hostname verification bypass and PEM parsing that can block the event loop.
- [Over a trillion npm downloads in a single month](https://jonchurch.com/npm-global-trend/) — Jon Church's chart of total npm registry downloads over time with selectable ranges and monthly totals (the chart data was still loading when read).
- [Release a batch of packages with one 2FA approval](https://github.blog/changelog/2026-11-30-npm-batch-approval-releases-for-staged-packages/) — npm staged publishing can now group one staged version per package into a batch approved with a single second factor, avoiding partial monorepo releases that break installs.
- ['Import Text' has been unflagged](https://github.com/nodejs/node/pull/67778) — Removes the `--experimental-import-text` flag so `with { type: 'text' }` imports work without opting in, following Chrome and Firefox shipping the proposal unflagged.

### Articles and tutorials

- [The Demise of Deno](https://kitsonkelly.com/posts/demise-of-deno) — Kitson Kelly, an early Deno engineer, argues Deno never found a purpose to sustain it, squeezed by the push for Node compatibility, Bun's acquisition and agentic coding making developer experience matter less. He sees the team's move to Cloudflare as a good home but concludes the best did not win.
- [Node's Event Loop Delay Monitor Has Been Lying to You](https://jomi-se.com/posts/nodejs-event-loop-delay-monitor/) — `monitorEventLoopDelay()` samples on a timer, so samples that should have landed during a stall are never recorded (coordinated omission) and long blocks barely move the percentiles. Use `createHistogram().recordCorrected(value, expectedInterval)` or a monitor that backfills missed samples.
- [Where await Goes in Node.js](https://undefinedstack.com/dives/node-event-loop/) — Traces how an `await` on a TCP read returns via kernel readiness and libuv's loop, while a file read runs on libuv's thread pool and posts back, and how a busy loop or full pool delays each kind.
- [What 5,400 Malicious npm Packages Reveal About Supply Chain Risk](https://www.databricks.com/blog/what-5400-malicious-npm-packages-reveal-about-software-supply-chain-risk-2026) — Databricks found hijacked legitimate packages were only 7% of malicious packages but over 99% of their downloads. Attackers increasingly target build pipelines, trusted publishing and AI tooling such as MCP servers, and registry takedowns lag public reports.

### Code and tools

- [Crawlee 4.0: Web Scraping and Browser Automation for Node](https://crawlee.dev/) — Apify's open-source scraping toolkit for JavaScript and Python that handles crawling, proxies, blocking and browser control.
- [Crawlee v4 migration guide](https://crawlee.dev/js/docs/upgrading/upgrading-to-v4) — v4 is native ESM on Node 22.15+ and TypeScript 5.9+ with separate navigation and handler timeouts, zod validation, a new Configuration class and impit as the default HTTP client. `npx @crawlee/upgrade` prints a prompt for a coding agent to do the migration.
- [GTKX 2.0: Build Native Linux Desktop Apps with React and Node](https://gtkx.dev/blog/gtkx-2-0) — GTKX renders React components as real GTK and Adwaita widgets on Node. 2.0 binds Adwaita by default for smaller builds, adds GObject-style APIs, a Storybook explorer and a `gtkx upgrade` command, and removes 1.x deprecations.
- [flatted: Serialize Circular Structures to JSON](https://github.com/WebReflection/flatted) — A small, fast library from the author of CircularJSON that flattens objects into an indexed list when stringifying and restores references when parsing; data must otherwise be JSON-compatible.
- [PureImage 0.5](https://github.com/joshmarinacci/node-pureimage) — Pure JavaScript implementation of the 2D Canvas API for Node (newsletter blurb).
- [Now passes 919 of 1,040 canvas tests](https://github.com/joshmarinacci/node-pureimage/releases/tag/v0.5.0) — PureImage 0.5 release notes on Web Platform Tests canvas coverage (newsletter blurb).
- [cross-spawn 8.0](https://github.com/moxystudio/node-cross-spawn) — Cross-platform drop-in for `spawn` and `spawnSync`, now an ES module with named exports only (newsletter blurb).
- [pnpm 12.26](https://pnpm.io/blog/releases/12.26.0) — Installs CLI tools like jq and gh from publishers' release archives with per-platform lockfile checksums, splits `supportedArchitectures`, adds `sideEffectsCache.key` and runs scripts via an absolute `/bin/sh`.
- [vlt 1.9](https://www.vlt.io/blog/vlt-1-9) — Adds `vlt stage` so CI uploads a release that a maintainer approves with a second factor, and `vlt trust` to manage which CI workflows may publish without a stored token.
- [Puppeteer 26.0](https://github.com/puppeteer/puppeteer/releases/tag/puppeteer-core-v26.0.0) — New major of the headless Chrome and Firefox control library (newsletter blurb).
- [Baileys 7.0](https://github.com/WhiskeySockets/Baileys) — Unofficial WebSocket-based TypeScript library for the WhatsApp Web API (newsletter blurb).

### Elsewhere in the ecosystem

- [Hammerspoon](https://www.hammerspoon.org/) — Open-source macOS automation tool that exposes apps, windows, hotkeys and files to a scripting engine.
- [You can now script Hammerspoon with JavaScript](https://www.hammerspoon.org/2/main/js/getting-started.html) — Getting-started guide for Hammerspoon 2's JavaScript config: reloading, object lifetimes, hotkeys, watchers, `hs.ui` and splitting config with `require()`.
- [Advent of Code](https://adventofcode.com/) — The 2026 edition of the annual programming puzzle calendar, with 12 days of puzzles.
- [Next.js 16.5](https://nextjs.org/blog/next-16-5) — Faster Turbopack builds (about 4.2x faster cold compiles, 38% less memory), cross-deployment reuse for `'use cache: remote'`, `next build --analyze`, cache GC on by default, Request Insights, per-link navigation prefetch and scheduled agent upgrades in CI.
- [Next.js is experimenting with native languages](https://nextjs.org/blog/native-languages-in-nextjs) — Experimental `route.go` and `proxy.go` let Go handlers sit beside TypeScript routes, compiled into one executable, and `next start` is being rewritten in Go. Early numbers: 81% less CPU on a workload and 4.3x throughput when Go routes skip Node.
- [HTMHell Advent Calendar](https://www.htmhell.dev/adventcalendar/) — A daily HTML-focused article, talk or tool each day up to Christmas, with past years linked.

## Packages and tools

- [@nestjs/platform-express](https://www.npmjs.com/package/@nestjs/platform-express) — Nest's Express adapter, previously the default HTTP layer. · area: web-frameworks
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — Nest framework core; 12.3 adds a NodeAdapter that runs on node:http, default in Nest 13. · area: web-frameworks
- [tar](https://www.npmjs.com/package/tar) — Tar archive library; v8 is a promise and web-stream rewrite with security fixes that will not reach 7.x. · area: utilities
- [npm](https://www.npmjs.com/package/npm) — npm CLI, which still bundles tar 7; staged publishing now supports batch approvals. · area: build-tooling
- [pacote](https://www.npmjs.com/package/pacote) — npm's package fetcher, part of the proposed tar 8 migration. · area: build-tooling
- [node-gyp](https://www.npmjs.com/package/node-gyp) — Native addon build tool, part of the proposed tar 8 migration. · area: build-tooling
- [Node.js 26 LTS](https://nodejs.org/en/blog/release/v26.14.0) — 26.14 adds fs.mkstemp() for atomic temp files. · area: runtime
- [Deno](https://deno.com) — JavaScript runtime whose team moved to Cloudflare, per Kitson Kelly's essay. · area: runtime
- [crawlee](https://www.npmjs.com/package/crawlee) — Scraping and browser automation toolkit; v4 is ESM-only with an agent-driven migration tool. · area: utilities
- [@crawlee/upgrade](https://www.npmjs.com/package/@crawlee/upgrade) — Generates a migration prompt for upgrading to Crawlee v4. · area: cli-terminal
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation that Crawlee switches to when plain HTTP is not enough. · area: testing
- [GTKX](https://gtkx.dev) — Build native GTK and Adwaita Linux desktop apps with React on Node; 2.0 release. · area: frontend-ui
- [flatted](https://www.npmjs.com/package/flatted) — Serialises and restores circular structures as JSON. · area: utilities
- [pureimage](https://www.npmjs.com/package/pureimage) — Pure JS 2D Canvas API for Node; 0.5 passes 919 of 1,040 WPT canvas tests. · area: utilities
- [cross-spawn](https://www.npmjs.com/package/cross-spawn) — Cross-platform spawn replacement; 8.0 is ESM with named exports only. · area: utilities
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 12.26 installs CLI tools from publishers' release archives. · area: build-tooling
- [vlt](https://www.vlt.io) — npm-compatible package manager; 1.9 adds staged publishing and trusted publishing management. · area: build-tooling
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome and Firefox control; 26.0 release. · area: testing
- [baileys](https://www.npmjs.com/package/baileys) — Unofficial WhatsApp Web API library over WebSockets; 7.0 release. · area: messaging-queues
- [Hammerspoon](https://www.hammerspoon.org) — macOS automation tool; v2 beta is scriptable in JavaScript. · area: utilities
- [next](https://www.npmjs.com/package/next) — Next.js 16.5 with faster Turbopack builds and experimental Go route handlers. · area: web-frameworks

## Worth learning next

- How event loop delay histograms sample, and how to add a watchdog (e.g. a timer-drift check) that catches long blocks in production services.
- Plan the December Node security upgrade and audit dependencies that pull in tar 7.

## Source

- Issue on the web: https://nodeweekly.com/issues/650
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23c8a23344cf14)
