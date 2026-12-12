---
title: "Node Weekly #651: A proposal that could double Node HTTP server throughput"
source: "Node Weekly"
date: 2026-12-10
topic: nodejs
tags: [node-weekly, http, performance, security-releases, fetch]
link: "https://nodeweekly.com/issues/651"
gmail_thread: "1a2611fb9584cdd7"
---

## Summary
The lead item is a PR adding an option to http.createServer() so native code handles sockets and HTTP parsing and passes requests to JavaScript in batches. A basic benchmark goes from 36k to 83k req/s, and Express and Fastify tests already pass with it. Also in this issue: scheduled security releases for Node 26, 24 and 22 fixing 17 vulnerabilities (four high), a fetch response.clone() memory trap, Hono 5.0, and an experimental built-in YAML parser landing on main.

## Key takeaways
- The batched HTTP mode could become the default and speed up the whole ecosystem without framework changes. Worth tracking.
- The December security releases fix an HTTP/2 respondWithFD() crash and tighten TLS client-cert and IPv6 hostname checks. Some users report socket hang-ups on outgoing HTTPS through proxies after upgrading.
- response.clone() buffers the whole body in memory while the clone goes unread. Use a TransformStream to peek at the first few KB instead.
- Fastify 6 RC requires Node 24+, and dependencies are dropping Node 20/22. Plan runtime upgrades.
- 47.6% of popular npm packages now ship ESM. Hono 5 is ESM-only with Standard Schema validation via defineHandler().
- Tools: Helmet 9 for security headers, Postgres.js 4.3 adds an onerror callback for sql.listen, and Aedes MQTT broker 2.x fixes a high-severity DoS.

## Links

### Featured

- [Could a 'Batched' Mode Double Node's HTTP Server Throughput?](https://github.com/nodejs/node/pull/68139) — Matteo Collina's PR adds an experimental, off-by-default `batched: true` option to `http.createServer()` and `https.createServer()`. Sockets, TLS and llhttp parsing run in C++ and each loop iteration's requests reach JavaScript in one batch; a hello-world benchmark went from 36.0k to 83.1k req/s over HTTP and 19.4k to 49.0k over HTTPS.
- [Matteo's hope for adopting it by default](https://github.com/nodejs/node/pull/68139#issuecomment-7579655848) — Comment on the same PR where Matteo suggests the whole ecosystem could get faster if the batched transport became the default.
- [This Week's Node.js Security Releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases) — The 9 December releases fix 17 vulnerabilities (4 high, 12 medium, 1 low) and update llhttp, OpenSSL, undici and zstd. High-severity fixes cover an HTTP/2 `respondWithFD()` use-after-free crash, a TLS renegotiation certificate flaw, an IPv6 hostname verification bypass and PEM parsing that can block the event loop.
- [Node 26.15.0](https://nodejs.org/en/blog/release/v26.15.0) — LTS security release for the 26.x line with TLS, HTTP/2, crypto and fs fixes and updates to undici, OpenSSL 3.5.10 and llhttp.
- [Node 24.24.0](https://nodejs.org/en/blog/release/v24.24.0) — LTS security release for 24.x, mostly TLS and HTTP/2 fixes plus OpenSSL, undici and llhttp updates.
- [Node 22.24.0](https://nodejs.org/en/blog/release/v22.24.0) — LTS security release for 22.x with TLS and HTTP/2 fixes and updates to undici, llhttp, OpenSSL and zlib.
- [Reports of occasional socket hang up errors](https://github.com/nodejs/node/issues/68144) — Since 24.24.0, 22.24.0 and 26.15.0, a custom `http.Agent` that wraps a connected socket in TLS fails with "socket hang up". The suspected cause is a new pending-read check that peeks the raw TCP handle and mistakes TLS handshake bytes for unread data.

### In brief

- [TypeScript 7.1 Release Candidate is out](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/) — Adds import attributes in ambient modules, source phase imports, an `es2026` target and performance and memory gains, with stable expected in about two weeks.
- [TypeScript 7.1 API](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/#typescript-7.1-api) — The headline feature: a public API for building tools on TypeScript's syntactic and semantic analysis, split into entry points such as `typescript/sync`, `typescript/fs` and `typescript/ast`, with snapshots for incremental updates.
- [47.6% of popular npm packages include ESM](https://github.com/wooorm/npm-esm-vs-cjs) — Titus Wormer's dataset tracking how popular npm packages split between ESM, dual, faux ESM and CJS over time. The copy read showed an earlier crawl; the newsletter cites the latest tally of 47.6% with ESM.
- [node:formats/yaml lands on main](https://github.com/nodejs/node/pull/67157) — Adds an experimental, flagged, parse-only YAML module with a `parse()` function modelled on Bun's. The parser is a dependency-free YAML 1.2 implementation passing 400 of 402 official test cases.
- [Fastify 6 Release Candidate](https://github.com/fastify/fastify/issues/6834#issuecomment-7549727721) — The Fastify v6 planning issue; the main breaking change is raising the minimum Node.js version to 24, plus removing deprecations, with v5 maintained on a separate branch.

### Articles and tutorials

- [How a 4KB HTTP Response Preview Ended Up Buffering a 64MB Download](https://octri.dev/blog/how-a-response-preview-buffered-an-entire-download) — `response.clone()` tees the body, and an unread clone queues every chunk, so a 4 KB peek kept a 64 MB download in memory. Piping through a `TransformStream` that copies only the first 4,096 bytes while forwarding chunks kept retained memory near 0.07 MB.
- [Hono 5.0: Half the Size, ESM Only, and 'Agent-First'](https://github.com/honojs/hono/releases/tag/v5.0.0) — The core package is about half its v4 size, ESM-only, and runtime adapters move to `@hono/*` packages. New `defineHandler()` and `composeHandlers()`, Signals for Hono JSX, plus Hono CLI 1.0, starter templates and agent skills.
- [Standard Schema](https://standardschema.dev/) — A family of shared TypeScript interfaces so tools can accept any compliant schema library (Zod, Valibot and others) for types and validation without custom adapters.
- [Hono v5 migration guide](https://hono.dev/docs/guides/migrating-to-v5) — v5 needs Node 22.12+, is ESM-only and moves adapters like `hono/bun` to `@hono/bun`; it also tightens types for query and JSON helpers, changes wildcard and signed-cookie behaviour and removes `app.mount()` and `app.fire()`.
- [In Defence of Lockfiles](https://nesbitt.io/2026/12/07/in-defence-of-lockfiles.html) — Andrew Nesbitt argues lockfiles give reproducible deploys, consistent CI, easy rollbacks, auditable history and fast advisory checks. Frequent security updates are a burden, but he wants to control when dependencies change.
- [Why I Can't Fully Migrate to Post-Quantum Cryptography Yet](https://adventures.nodeland.dev/archive/why-i-cannot-fully-migrate-to-post-quantum/) — Matteo Collina can move some workflows to post-quantum encryption, but not SSH authentication or signing: GitHub still recommends Ed25519 and does not document post-quantum keys, and GnuPG lacks post-quantum signatures.

### Code and tools

- [tui: Build Terminal Apps in TypeScript, But Compile to Native](https://tui-sdk.dev/) — Vercel Labs' TypeScript library for terminal apps that runs on Node 24+ in development and can be compiled with scriptc into one native executable that starts faster and uses less memory.
- [scriptc](https://scriptc.dev/) — A compiler that turns TypeScript and JavaScript, including npm dependencies, into native executables or WebAssembly and reports how well its Node API usage is supported.
- [tui examples](https://tui-sdk.dev/docs/examples) — Single-file interactive demos (fireworks, a koi pond, a raycaster, a chat UI) that run in the browser or Node and compile to native.
- [tui GitHub repo](https://github.com/vercel-labs/tui) — Source for the experimental library, with UI components, input and rendering, testing tools and hooks for AI agents to drive running apps.
- [OpenOrange: Run Cloudflare Workers on Your Own Servers](https://github.com/rivet-dev/open-orange) — Apache-licensed reimplementation that runs existing Cloudflare Workers and Durable Objects on AWS, GCP, Azure or your own machines without code changes, with S3-backed storage and no Workers limits.
- [Helmet 9: Security Headers for Express Apps](https://evanhahn.com/helmet-9/) — Evan Hahn's release post: a few minor breaking changes, dropping unsupported Node versions and tightening handling of invalid inputs, expected to affect few users.
- [Helmet](https://helmet.js.org/) — Project site for the middleware that sets security headers such as Content-Security-Policy and Strict-Transport-Security in Node and Express apps.
- [xmlbuilder2 5.0: An XML Builder Library](https://github.com/oozcitak/xmlbuilder2) — MIT-licensed library that wraps DOM nodes with chainable methods to create, parse and serialise XML and convert between XML and JS objects; also usable in browsers.
- [node-pushnotifications: One API for Cross-Platform Push Notifications](https://github.com/appfeel/node-pushnotifications) — Sends notifications through FCM, APNs, Web Push, WNS and ADM in one call with a unified response format, silent notification support and TypeScript types; needs Node 24+.
- [Aedes 2.0 / 2.1](https://github.com/moscajs/aedes) — Barebones MQTT broker for Node (newsletter blurb).
- [Fixes a high severity DoS vulnerability](https://github.com/moscajs/aedes/releases/tag/v2.0.0) — Aedes 2.0 release with a DoS fix that will not reach 1.x (newsletter blurb).
- [globby 17.0](https://github.com/sindresorhus/globby) — User-friendly glob matching library (newsletter blurb).
- [.gitignore handling now behaves more like Git's](https://github.com/sindresorhus/globby/releases/tag/v17.0.0) — globby 17 release with closer-to-Git ignore rules and faster Git-aware searches (newsletter blurb).
- [Postgres.js 4.3](https://github.com/porsager/postgres) — Fast, full-featured Postgres client for Node (newsletter blurb).
- [sql.listen now takes an onerror callback](https://github.com/porsager/postgres/releases/tag/v4.3.0) — Postgres.js 4.3 release so apps can detect missed LISTEN notifications (newsletter blurb).
- [CMake.js 9.0](https://github.com/cmake-js/cmake-js) — CMake-based build tool for native Node addons (newsletter blurb).
- [Now uses tar 8](https://github.com/cmake-js/cmake-js/releases/tag/v9.0.0) — CMake.js 9 release that moves to tar 8 and needs newer Node versions (newsletter blurb).
- [Inquirer 15.0](https://github.com/SBoudrias/Inquirer.js) — Collection of common interactive CLI prompts (newsletter blurb).
- [Drops Node 20 support](https://github.com/SBoudrias/Inquirer.js/releases/tag/inquirer%4015.0.0) — Inquirer 15 release with fixes and Node 20 dropped (newsletter blurb).
- [Piscina 5.4](https://github.com/piscinajs/piscina) — Fast worker thread pool for Node (newsletter blurb).

### Elsewhere in the ecosystem

- [Why not rewrite ESLint in Rust too?](https://github.com/eslint/eslint/discussions/21626) — Nicholas Zakas does not foresee a full Rust rewrite, citing a small volunteer team, the loss of JavaScript expertise and plugin compatibility, while leaving room for Rust in native modules such as an experimental TypeScript parser.
- [Chrome's CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) — Chrome's roundup of 33 web UI features shipped this year, grouped by components, scroll and animation, layout and typography and productivity, each with code and demos.
- [node-cobol](https://github.com/IonicaBizau/node-cobol) — A bridge for running COBOL code from Node (newsletter blurb).
- [node-cobol now has a COBOL interpreter written in JavaScript](https://github.com/IonicaBizau/node-cobol/releases/tag/3.0.0) — Release 3.0.0 adds a JS interpreter for a COBOL subset (working storage, PICTURE and VALUE clauses, DISPLAY, ACCEPT, MOVE and more) so simple programs run without the cobc compiler.

## Packages and tools

- [Node.js http batched mode](https://github.com/nodejs/node/pull/68139) — Proposed native batched transport for http and https servers, roughly doubling hello-world throughput. · area: http-networking
- [Node.js security releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases) — 26.15.0, 24.24.0 and 22.24.0 fix 17 vulnerabilities, four high. · area: runtime
- [llhttp](https://github.com/nodejs/llhttp) — Node's HTTP parser, run natively in the batched mode and updated in the security releases. · area: http-networking
- [undici](https://www.npmjs.com/package/undici) — Node's HTTP client behind fetch; updated in the security releases. · area: http-networking
- [express](https://www.npmjs.com/package/express) — Web framework whose tests already pass on the batched mode. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Web framework; v6 RC requires Node 24+. · area: web-frameworks
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 7.1 RC adds a public API for tools. · area: build-tooling
- [node:yaml](https://github.com/nodejs/node/pull/67157) — Experimental built-in YAML 1.2 parser landed on Node's main branch. · area: data-validation
- [hono](https://www.npmjs.com/package/hono) — Multi-runtime web framework; 5.0 is half the size, ESM-only, with defineHandler() and Standard Schema validation. · area: web-frameworks
- [@standard-schema/spec](https://www.npmjs.com/package/@standard-schema/spec) — Shared validation interface used by Hono 5's defineHandler(). · area: data-validation
- [zod](https://www.npmjs.com/package/zod) — Schema validation library usable with Hono 5 via Standard Schema. · area: data-validation
- [valibot](https://www.npmjs.com/package/valibot) — Modular schema validation library usable with Hono 5. · area: data-validation
- [tui](https://github.com/vercel-labs/tui) — Vercel Labs library for terminal apps in TypeScript that compile to native. · area: cli-terminal
- [scriptc](https://scriptc.dev) — Compiles TypeScript and JavaScript to native executables or WebAssembly. · area: build-tooling
- [OpenOrange](https://github.com/rivet-dev/open-orange) — Runs Cloudflare Workers and Durable Objects on any cloud or your own servers. · area: devops-infra
- [helmet](https://www.npmjs.com/package/helmet) — Security headers middleware for Express; v9 has minimal breaking changes. · area: security
- [xmlbuilder2](https://www.npmjs.com/package/xmlbuilder2) — Build, parse and serialise XML with chained calls; 5.0 release. · area: utilities
- [node-pushnotifications](https://www.npmjs.com/package/node-pushnotifications) — One send() API for push notifications across iOS, Android, web, Windows and Amazon. · area: messaging-queues
- [aedes](https://www.npmjs.com/package/aedes) — Barebones MQTT broker; 2.x fixes a high-severity DoS. · area: messaging-queues
- [globby](https://www.npmjs.com/package/globby) — Glob matching; 17.0 improves .gitignore handling and Git-aware search speed. · area: utilities
- [postgres](https://www.npmjs.com/package/postgres) — Postgres.js client; 4.3 adds an onerror callback for sql.listen. · area: databases-orms
- [cmake-js](https://www.npmjs.com/package/cmake-js) — CMake build tool for native addons; 9.0 uses tar 8. · area: build-tooling
- [inquirer](https://www.npmjs.com/package/inquirer) — Interactive CLI prompts; 15.0 drops Node 20. · area: cli-terminal
- [piscina](https://www.npmjs.com/package/piscina) — Worker thread pool for Node; 5.4 release. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; its creator explains why it will not be rewritten in Rust. · area: build-tooling
- [cobol](https://www.npmjs.com/package/cobol) — node-cobol bridge for running COBOL from Node; 3.0 adds a JS interpreter. · area: utilities

## Worth learning next
- How Node's HTTP parser (llhttp) and native/JS boundary costs affect throughput
- Web Streams tee/clone semantics and backpressure in Node fetch

## Source

- Issue on the web: https://nodeweekly.com/issues/651
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2611fb9584cdd7)
