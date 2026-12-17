---
title: "JavaScript Weekly #814: Why ESLint isn't being rewritten in Rust"
source: "JavaScript Weekly"
date: 2026-12-09
topic: nodejs
tags: [javascript-weekly, tooling, eslint, typescript, testing]
link: "https://javascriptweekly.com/issues/814"
gmail_thread: "1a257377945bba48"
---

## Summary
ESLint's creator explains why the project won't follow the trend of rewriting JS tooling in Rust: its plugin ecosystem and volunteer team matter more. He also shares a modernization plan (built-in TypeScript, an async core, cross-file rules). Other items: TanStack Oracles, a property-style testing approach where plain-English "laws" are checked across thousands of generated scenarios; the TypeScript 7.1 RC; TC39 Import Text reaching Stage 4; Hono 5.0; and projects closing external PRs because of opaque AI-written submissions.

## Key takeaways
- Rewriting a tool in a faster language is not automatically worth it when a JS plugin ecosystem is the main value.
- TanStack Oracles generates scenarios from written rules and has already found bugs in lru-cache. An interesting testing model for agent-written code.
- TypeScript 7.1 RC claims up to 2.2x faster type checking than 7.0 and adds an experimental WASM build.
- Import Text (Stage 4) allows importing text files as strings with { type: "text" }.
- Miro removed the last of AngularJS in 30 working days with agent help, but keeping the agents on track took a lot of work.
- ESM adoption: 47.6% of popular packages include ESM and 22% are ESM-only.

## Links

### Lead stories

- [Why Not Rewrite ESLint in Rust?](https://github.com/eslint/eslint/discussions/21626) — The ESLint team explains that a volunteer team, a JavaScript contributor base and a huge JS plugin ecosystem make a full rewrite a bad trade; most slowness is fixable in JS (deopts, GC pressure), and Rust will be used selectively through native modules, starting with a new TypeScript parser.
- [Rust is the future of JavaScript infrastructure](https://leerob.com/rust) — Lee Robinson's essay, with a 2026 update, on Rust tools such as SWC, Turbopack and Biome replacing Babel, Terser and webpack.
- [ESLint modernization plan](https://github.com/eslint/eslint/discussions/21623) — The roadmap: TypeScript in core, environment awareness, async rules and parsing, following imports, project-wide dependency graphs and cross-file rules, dependency-aware caching and plugin lifecycle hooks, with a request for sponsors.
- [Introducing TanStack Oracles](https://tanstack.com/blog/introducing-tanstack-oracles) — A testing approach where you write laws, generate random operation histories, drive the real code and an independent model side by side, shrink any failure and even mutation-test the oracle itself.
- [lru-cache bugs found by model comparison](https://github.com/isaacs/node-lru-cache/issues/427) — An issue listing eight bugs in lru-cache 11.5.3 found this way, such as pop() returning undefined for falsy values and set() throwing on unusual Promises, all now fixed on main.

### In brief

- [Announcing TypeScript 7.1 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/) — Adds import attributes in ambient modules, source phase imports, an es2026 target, new API entry points, content mappers for single-file components, experimental Wasm builds and performance work.
- [Import Text proposal](https://github.com/tc39/proposal-import-text) — The proposal for importing a file as a string with a text import attribute, which the newsletter reports has reached Stage 4.
- [Video.js is closing external pull requests](https://videojs.org/blog/closing-external-pull-requests) — A flood of hard-to-review AI-generated PRs led the project to stop accepting outside PRs; contributors should use issues, Discussions or Discord instead.
- [Sindre Sorhus disables external PRs](https://bsky.app/profile/sindresorhus.com/post/3mwtgzhv7uk2t) — A short post saying he has turned off outside pull requests across all his repositories while continuing to maintain the projects.

### Releases

- [Hono 5.0](https://github.com/honojs/hono/releases/tag/v5.0.0) — The core package is about half the size, with experimental defineHandler() and JSX Signals plus Hono CLI 1.0 and agent skills; it goes ESM only on Node 22.12+ and moves runtime adapters into separate packages.
- [Migrating to Hono v5](https://hono.dev/docs/guides/migrating-to-v5) — Step-by-step guide covering the CommonJS removal, adapter moves, c.req.json() returning unknown, c.json() throwing on non-serializable values and removed APIs such as app.mount.
- [Next.js 16.5](https://nextjs.org/blog/next-16-5) — About 4.2x faster cold Turbopack compiles with 38% less memory, cross-deployment remote caching, next build --analyze, Turbopack GC on by default, a navigation prefetch mode, next upgrade --ci and an image safe mode.
- [Native languages in Next.js](https://nextjs.org/blog/native-languages-in-nextjs) — Experimental route.go and proxy.go files let you write route handlers in Go, and next start is being rewritten in Go, with benchmarks showing 81% less CPU and up to about 25,800 requests per second.
- [December 2026 Node.js security releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases) — The Dec 9 releases (v26.15.0, v24.24.0, v22.24.0) fix 19 vulnerabilities, four rated high, including an HTTP/2 use-after-free crash and TLS certificate validation bypasses.
- [vlt 1.9](https://www.vlt.io/blog/vlt-1-9) — Adds vlt stage, which holds a publish until it is approved, and vlt trust, which sets up token-free trusted publishing from CI.
- [Storybook 11](https://storybook.js.org/blog/storybook-11/) — Ships agent skills for Claude Code and Codex, a headless CLI, agent-readable docs, a type-safe factory API, a 29% smaller install and a new review page.
- [Motion](https://motion.dev/) — Homepage of the animation library for React, JavaScript and Vue; the page does not list what changed in v15, which the newsletter mentions.
- [Rolldown 1.4](https://github.com/rolldown/rolldown/releases/tag/v1.4.0) — Adds experimental import defer support and makes the native MagicString always on, with a few small breaking behavior changes.
- [SvelteKit 3.5](https://github.com/sveltejs/kit/releases/tag/@sveltejs/kit@3.5.0) — Supports TypeScript 7.1+ and the tsrs tool for generating types and checking tsconfig, plus preload and warning fixes.
- [Preact 11.3](https://github.com/preactjs/preact/releases/tag/11.3.0) — preact/debug now warns about deeply nested invalid HTML, and the release fixes useId, Suspense and DOM update bugs while trimming bundle size.

### Articles and videos

- [WebGPU for Two Computers](https://wcandillon.dev/articles/webgpu-for-two-computers) — William Candillon treats the CPU and GPU as two machines across a bus and sketches Ombre, a compiler that uses a use gpu directive and JSX-style deferred calls to emit both JavaScript and WGSL.
- [React for Two Computers](https://overreacted.io/react-for-two-computers/) — Dan Abramov's essay framing React Server Components as one program split across time and two machines, with JSX as potential calls; the WebGPU piece builds on it.
- [Ombre pond prototype](https://wcandillon.github.io/retine/examples/pond) — The linked demo of the prototype; the page returned a 404 when fetched. (not read: failed)
- [DevTools papercuts](https://calendar.perfplanet.com/2026/devtools-papercuts/) — Recording a trace inflates timers, DOM edits, logging, clicks and network costs through stack capture, invalidation tracking and CDP overhead, so measure with DevTools closed or those features off, warm up first and use an external network shaper.
- [devtools-papercuts agent skill](https://github.com/kurtextrem/devtools-papercuts) — Packages the article's pitfalls as an agent skill with reproduction scripts, installable with npx skills add.
- [WebAssembly from the Ground Up](https://wasmgroundup.com/) — A book that teaches Wasm by building a compiler in JavaScript for a small language called Wafer; the newsletter says it is now free, while the cached site copy still read like a paid product.
- [WebAssembly from the Ground Up (PDF)](https://wasmgroundup.com/book/WebAssembly_from_the_Ground_Up.pdf) — A book of more than 300 pages that teaches WebAssembly by building a compiler for a small language, Wafer, covering the binary format, functions, locals, memory, control flow, integer encoding, calls into JavaScript and string literals.
- [How Miro got rid of AngularJS in thirty working days](https://miro.com/articles/engineering/how-miro-got-rid-of-angular-in-thirty-working-days/) — One engineer directed coding agents through the codebase in dependency order, tracked progress with a CI reference counter and shipped behind feature flags with human review, though hidden side effects still needed judgment.
- [CSS is eating JavaScript](https://www.youtube.com/watch?v=2JztBKcTULU) — Kevin Powell's 32-minute ZurichJS talk on scroll-driven animations, attr(), style queries and if() taking over jobs that used to need scripts, framed as cooperation rather than competition.
- [How We Removed 28k Lines of Code, One Knip at a Time](https://www.youtube.com/watch?v=sQPPJEQQJNM) — Dominik Dorfmeister of Sentry explains using Knip to find unused files, exports and dependencies, the edge cases they hit and how to stop dead code coming back.
- [How Roblox loads games in the browser](https://about.roblox.com/newsroom/2026/12/how-roblox-made-it-possible-to-load-games-in-browser) — Roblox replaced Wasm threads, which used too much memory on Android, with JSPI-based fibers to run its engine in the browser.
- [React Loves Web Components (Mostly)](https://marmelab.com/blog/2026/12/03/react-loves-web-components-mostly.html) — React 19 handles properties and forms with custom elements well, but event naming, properties being written on every change, defining elements before render and SSR hydration still trip people up.

### Code and tools

- [Anime.js 5.0](https://github.com/juliangarnier/anime/releases/tag/v5.0.0) — Adds a visual editor, a muted option, spring stretch() and parseColor(), with breaking changes such as read-only durations and utils.get() returning rgba() colors.
- [Anime.js editor](https://animejs.com/editor) — A local visual editor that tweaks animations in the browser and writes the changes back to your source files.
- [ArkType 3.0](https://arktype.io/docs/blog/3.0) — The runtime validator adds a build-time precompilation plugin, a migration path from Zod and codecs with encode support.
- [Tinybrowser](https://tinybrowser.ericc.ch/) — An embeddable browser engine shipped as Wasm or a roughly 21MB native binary that passes about 70% of Web Platform Tests subtests.
- [Tinybrowser repository](https://github.com/tinybrowser-dev/tinybrowser) — Rust source for the headless engine, which exposes CDP and WebDriver for automation.
- [COBE](https://cobe.vercel.app/) — A tiny (about 6KB) WebGL globe component with markers and arcs.
- [COBE flat map](https://cobe.vercel.app/flat) — Demo of the new flat map projection.
- [COBE repository](https://github.com/shuding/cobe) — Source and API docs for the globe library.
- [Valdi 1.0](https://github.com/Snapchat/Valdi/releases/tag/1.0.0) — Snap's framework reaches a stable API with a deprecation policy, full support for iOS, Android and macOS, Web in beta, and Xcode 27 support.
- [What is Valdi](https://developers.snap.com/valdi/start-about) — Explains that Valdi compiles TypeScript view code to real native UI rather than wrapping a web view.
- [noble-curves 2.5](https://github.com/paulmillr/noble-curves/releases/tag/2.5.0) — Makes P-256, P-384 and P-521 operations 20 to 25% faster and adds an allowEmptyDST option, with a few breaking behavior fixes and TypeScript 5.7+ required.
- [Crawlee 4](https://crawlee.dev/blog/crawlee-v4) — The scraping library adds transactional storage, session identities, separate timeouts, robots.txt crawl delays and 429 handling, a shared concurrency budget and the impit HTTP client.
- [Valibot 1.6](https://valibot.dev/blog/valibot-v1.6-release-notes/) — Faster checks, new trimmed and nonTrimmed actions, and stricter uuid, isbn, base64 and ip validators.

### Elsewhere in the ecosystem

- [ESM vs CommonJS on npm](https://bsky.app/profile/wooorm.com/post/3n43vggdk2c2t) — Titus Wormer's latest count: 47.6% of popular packages now ship ESM (up from 38.0% six months earlier) and 22% are ESM only (up from 16%).
- [npm-esm-vs-cjs data](https://github.com/wooorm/npm-esm-vs-cjs) — The script and data behind the count, which classifies the most-depended-on npm packages; the latest crawl covered 16,231 packages.
- [The Demise of Deno](https://kitsonkelly.com/posts/demise-of-deno) — A former core team member's view of what went wrong: the move to Cloudflare, chasing Node compatibility, funding pressure, Bun's acquisition and a developer-experience focus that suits agents poorly.
- [Side by Side](https://michidk.github.io/sidebyside/) — Opens one URL in Firefox, Chromium and Epiphany running in Linux VMs, all shown in a single tab for quick cross-browser checks.
- [Wax](https://tarides.com/blog/2026-11-26-wax/) — Tarides introduces Wax, a Rust-like syntax for WebAssembly, with an OCaml toolchain that converts between Wax, WAT and Wasm.

## Packages and tools

- [eslint](https://www.npmjs.com/package/eslint) — Linter; staying in JavaScript with selective Rust native modules and a modernization roadmap · area: build-tooling
- [TanStack Oracles](https://tanstack.com/blog/introducing-tanstack-oracles) — Model-based testing approach that compares code against an independent model and shrinks failures · area: testing
- [lru-cache](https://www.npmjs.com/package/lru-cache) — LRU cache for Node and browsers; eight bugs from 11.5.3 fixed on main · area: utilities
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript compiler; 7.1 RC adds source phase imports, an es2026 target and experimental Wasm builds · area: build-tooling
- [video.js](https://www.npmjs.com/package/video.js) — HTML5 video player, no longer accepting external pull requests · area: frontend-ui
- [hono](https://www.npmjs.com/package/hono) — Web framework for many runtimes; 5.0 halves its size, goes ESM only and moves adapters to separate packages · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — React framework; 16.5 speeds up Turbopack and adds experimental Go route handlers · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; December security releases v26.15.0, v24.24.0 and v22.24.0 fix 19 vulnerabilities · area: runtime
- [vlt](https://www.npmjs.com/package/vlt) — Package manager; 1.9 adds staged publishing with approval and token-free trusted publishing · area: build-tooling
- [storybook](https://www.npmjs.com/package/storybook) — UI component workshop; 11 adds agent skills, a headless CLI and a 29% smaller install · area: frontend-ui
- [motion](https://www.npmjs.com/package/motion) — Animation library for React, JavaScript and Vue; v15 released · area: frontend-ui
- [rolldown](https://www.npmjs.com/package/rolldown) — Rust bundler; 1.4 adds experimental import defer support · area: build-tooling
- [@sveltejs/kit](https://www.npmjs.com/package/@sveltejs/kit) — Svelte app framework; 3.5 supports TypeScript 7.1 and the tsrs tool · area: web-frameworks
- [preact](https://www.npmjs.com/package/preact) — Small React alternative; 11.3 adds nested-HTML warnings in debug mode and many fixes · area: web-frameworks
- [devtools-papercuts](https://github.com/kurtextrem/devtools-papercuts) — Agent skill documenting DevTools measurement pitfalls with repro scripts · area: ai-llm
- [Ombre](https://wcandillon.dev/articles/webgpu-for-two-computers) — Prototype compiler that splits one program into JavaScript and WGSL for CPU and GPU · area: frontend-ui
- [knip](https://www.npmjs.com/package/knip) — Finds unused files, exports and dependencies in JS and TS projects · area: build-tooling
- [animejs](https://www.npmjs.com/package/animejs) — Animation engine; 5.0 adds a visual editor and makes durations read-only · area: frontend-ui
- [arktype](https://www.npmjs.com/package/arktype) — Runtime type validation; 3.0 adds build-time precompilation and codecs · area: data-validation
- [Tinybrowser](https://github.com/tinybrowser-dev/tinybrowser) — Embeddable Rust browser engine with CDP and WebDriver, as Wasm or a native binary · area: testing
- [cobe](https://www.npmjs.com/package/cobe) — 6KB WebGL globe with markers, arcs and a flat map mode · area: frontend-ui
- [Valdi](https://github.com/Snapchat/Valdi) — Snap's framework compiling TypeScript views to native UI; 1.0 stabilises the API · area: frontend-ui
- [@noble/curves](https://www.npmjs.com/package/@noble/curves) — Audited elliptic curve cryptography; 2.5 speeds up NIST curves by 20 to 25% · area: security
- [crawlee](https://www.npmjs.com/package/crawlee) — Web scraping and crawling library; 4 adds transactional storage and session identities · area: http-networking
- [valibot](https://www.npmjs.com/package/valibot) — Modular schema validation; 1.6 speeds up checks and tightens several validators · area: data-validation
- [Side by Side](https://michidk.github.io/sidebyside/) — Cross-browser viewer showing one URL in three engines at once · area: testing
- [Wax](https://tarides.com/blog/2026-11-26-wax/) — Rust-like syntax and OCaml toolchain for WebAssembly · area: build-tooling

## Worth learning next
- Property-based testing in JS (fast-check) as a baseline for "laws"-style testing
- ESLint's flat config and plugin APIs ahead of the async core

## Source

- Issue on the web: https://javascriptweekly.com/issues/814
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a257377945bba48)
