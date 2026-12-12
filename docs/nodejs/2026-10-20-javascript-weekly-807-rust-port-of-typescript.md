---
title: "The up to 8x faster Rust port of TypeScript"
source: "JavaScript Weekly"
date: 2026-10-20
topic: nodejs
tags: [javascript-weekly, typescript, rust, security-releases, nodejs-releases, testing]
link: "https://javascriptweekly.com/issues/807"
gmail_thread: "1a15a89aa8e82645"
---

## Summary

Issue #807 of JavaScript Weekly leads with tsrs, an experimental Rust port of the Go-based TypeScript 7 compiler from Cloudflare and VoidZero, which claims up to 8x the speed of TypeScript 7.0, runs in WebAssembly and is heading into Oxc. It also covers two critical Next.js remote-code-execution fixes, upcoming Node.js security releases, and new Node.js versions. Articles include Miro's move of about 70,000 tests from Jest to Vitest with AI agents, and a Zod 3 to 4 upgrade that cut worker CPU by a third. Tool releases include Chokidar 6.0 and p-queue 10.0.

## Key takeaways

- tsrs is experimental but usable via `npx tsrs`; one early adopter reports typecheck time dropping from 80 seconds to 7.
- Next.js patched two critical RCE flaws (in `use cache` functions via a React Server Components bug, and in the image optimizer's SVG handling); upgrade to 16.4.1 or 15.5.28, as a public proof of concept exists.
- Node.js security releases were scheduled for the 26.x, 24.x and 22.x lines, with the top issue rated high.
- Node.js 26.12 can synchronously load most ES modules and marks the config file as stable; 24.22 LTS adds `util.throttle` and `util.debounce`.
- Zod 4 cut CPU by about a third for a service doing nearly 100 million parses a day, so validation library choice matters at high volume.
- The upstream React Server Components RCE (GHSA-xqc2-xf4c-x3h3) is fixed in 19.0.9, 19.1.10, 19.2.9 and 19.3.1, so apps using RSC outside Next.js need the update too.
- Chokidar 6.0 checks changes against the disk before reporting them, avoiding stray events after bursts of edits; p-queue 10.0 is dependency-free and an EventTarget.

## Links

### Lead stories

- [tsrs: Cloudflare and VoidZero's Rust Port of TypeScript](https://blog.cloudflare.com/typescript-rust-port/) — Cloudflare's announcement of tsrs, a faithful Rust port of the Go-based TypeScript 7 compiler that benchmarks up to 8x faster than TypeScript 7.0 with roughly 70% less memory. It compiles well to WebAssembly and was built together with Max Schwenk.
- [Hacker News discussion of tsrs](https://news.ycombinator.com/item?id=50167925) — The HN thread where a TypeScript team member says ideas from tsrs may flow back into TypeScript itself, while commenters argue over whether the Go port still makes sense.
- [Oxc](https://oxc.rs/) — The Rust-based JavaScript toolchain (parser, linter, transformer and more) that tsrs is set to become part of.
- [Porting TypeScript to Rust with agents](https://building.owner.com/tsrs) — Max Schwenk explains how coding agents ported the checker and how a 37,000-file monolith's typecheck fell from 80 seconds to 7, with memory dropping from 19 GiB to 5 GiB; wider benchmarks show 2.5x to 5x speedups and about a third of the memory.
- [Thank You, Deno: Competition Keeps JavaScript Moving](https://www.vlt.io/blog/competition-keeps-javascript-moving) — Darcy Clarke argues that Deno's permissions model and built-in TypeScript pushed Node and npm forward even though Deno itself never saw mass production use, and that competing runtimes are what drive standards.
- [Deno is joining Cloudflare](https://deno.com/blog/cloudflare) — Last week's announcement: the Deno team moves to Cloudflare, the runtime gets a final year of support and Deno Deploy closes in six months.

### In brief

- [Next.js security update, October 14, 2026](https://nextjs.org/blog/nextjs-security-update-october-14-2026) — Next.js 16.4.1 and 15.5.28 fix remote code execution in `use cache` functions through typed arrays, remote code execution in image optimisation via crafted SVGs, and a denial of service in App Router Server Actions.
- [React Server Components advisory GHSA-xqc2-xf4c-x3h3](https://github.com/react/react/security/advisories/GHSA-xqc2-xf4c-x3h3) — A critical (CVSS 9.5) RCE in the RSC server packages for webpack, Parcel and Turbopack, affecting the 19.0 to 19.3 lines and fixed in 19.0.9, 19.1.10, 19.2.9 and 19.3.1.
- [The use cache RCE: how a typed array bug in Next.js became remote code execution](https://hash-sec.com/blog/the-use-cache-rce-how-a-typed-array-bug-in-nextjs-became-remote-code-execution) — A proof-of-concept write-up showing how a framing desync in the React Flight protocol, triggered with typed arrays over shared ArrayBuffers, lets an attacker call server functions.
- [Node.js October 2026 security releases](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases) — Security fixes for the 26.x, 24.x and 22.x lines released on October 21, covering a DNS NUL truncation, TLS hostname checks fooled by fullwidth digits or leading-zero IPv4 addresses, and a Brotli decoder RCE (CVE-2026-111497); the top severity is high.
- [Jarred Sumner's AOT Bun preview](https://x.com/jarredsumner/status/2104739495895781679) — A post showing an experimental Bun build that started Claude Code's CLI 24% faster with 48% less memory and 46% less CPU, at the cost of a binary nearly twice as large.
- [bun build --compile --aot draft PR](https://github.com/oven-sh/bun/pull/45631) — A draft pull request that adds an AOT flag to Bun's compiler so it emits machine code with no JIT or bytecode; dozens of test files were still failing.

### Releases

- [Node.js v26.12.0 (Current)](https://nodejs.org/en/blog/release/v26.12.0) — Can now load most ES modules synchronously and marks the config file feature as stable.
- [Node.js v24.22.0 (LTS)](https://nodejs.org/en/blog/release/v24.22.0) — The LTS line gains `util.throttle` and `util.debounce`.
- [Astro 7.4](https://astro.build/blog/astro-740/) — Adds a `--timings` flag to `astro build` that shows where build time goes, plus experimental prerendering in parallel worker threads.
- [React Router 8.5](https://reactrouter.com/changelog#v850) — Deprecates its own view transition APIs in favour of React's `ViewTransition` component and adds an experimental API-only mode.
- [Pretext 1.0](https://github.com/chenglou/pretext/releases/tag/v1.0.0) — The DOM-free multiline text layout library ports the browsers' own line breakers, so its results match real rendering more closely.
- [React Native 0.88](https://reactnative.dev/blog/2026/10/19/react-native-0.88) — The latest React Native release.
- [Elysia 2.0 RC](https://next.elysiajs.com/blog/elysia-20-rc/) — Release candidate of the next major version of the Bun-first web framework.
- [ESLint 10.13](https://eslint.org/blog/2026/10/eslint-v10.13.0-released/) — A minor release of the linter.
- [tsup 9.0](https://github.com/egoist/tsup/releases/tag/v9.0.0) — A new major version of the esbuild-based TypeScript bundler.
- [Vuetify 4.3](https://github.com/vuetifyjs/vuetify/releases/tag/v4.3.0) — A minor release of the Vue Material component framework.

### Articles and videos

- [The Tetris Script That Becomes Snake Once Prettified?](https://trustsig.eu/blog/javascript-divergence/) — Robert Vähhi shows that Prettier, Terser, WebCrack and browser DevTools can all be made to emit a program that behaves differently from the input, cataloguing 186 techniques across more than 37 tools in six classes that can mislead reverse engineers.
- [Do Web Components Have a Future If Nobody is Writing Them?](https://nolanlawson.com/2026/10/19/do-web-components-have-a-future-if-nobody-is-writing-them/) — Nolan Lawson wonders what happens to web components when AI writes most code and hand-written HTML becomes rare, noting their unsolved SSR and accessibility gaps alongside the standards work they pushed forward.
- [ViteConf 2026: The Full Replay](https://www.youtube.com/watch?v=PfyIEgLzNYI) — About ten hours of ViteConf talks, covering Vite's 150 million weekly downloads, AI workflows, security, and how Astro and Nuxt use the environment API.
- [Void is now open source](https://blog.cloudflare.com/deploy-with-void/) — Cloudflare's post on Void, the Vite team's open-source SDK, CLI and self-hostable platform for building full-stack Vite apps and deploying them to Cloudflare.
- [How to Gaslight JavaScript Programmers (with Proxies)](https://www.bryanpg.com/articles/pragma-twice/proxy.html) — Bryan Gillespie uses editable examples from the game Pragma Twice to show how a `Proxy` can hide or rewrite properties, and covers its everyday uses such as logging and reactivity.
- [How Miro Moved 70,000 Tests from Jest to Vitest](https://nothing-else.blog/blog/we-migrated-70000-tests-from-jest-to-vitest-yes-in-2-months) — Sergey Nikitin describes a two-month, 97-PR migration driven by AI agents that raised throughput from 13 to 19 tests per second, cut CI memory by 30% and improved test isolation.
- [Upgrading to Zod 4 Cut Our Worker CPU by a Third](https://trigger.dev/blog/zod-4-got-rid-of-a-bunch-of-cpus-for-us) — Trigger.dev moved from Zod 3 to 4.5 and saw worker CPU drop by nearly a third, batch throughput rise 14% and trigger latency improve 18%, with one hot path doing about 98 million parses a day.
- [Using replace() as an Iterator](https://www.lazutkin.com/blog/2026-10-13-replace-as-an-iterator) — Eugene Lazutkin revisits calling `replace()` with a global regex and a callback purely to loop over matches, recommends `matchAll` for new code, and benchmarks it as slower than `exec` and `match`.
- [Recursion is DEAD and HTML Killed It](https://daverupert.com/2026/10/html-recursion/) — Dave Rupert tries Chromium's Declarative Partial Updates, using marker placeholders and `<template for>` to stream HTML out of order for cases like nested comment threads. Chrome's own docs for the proposal (linked from the issue) also cover the new insertion and streaming methods and a polyfill.
- [NightMonkey: Compiling JavaScript Ahead of Time to WebAssembly](https://vimeo.com/1234257957) — Chris Fallin's hour-long VMIL 2026 keynote on compiling JavaScript to WebAssembly ahead of time using static type inference.

### Code and tools

- [Maplair: A Batteries-Included, Tree-Shakeable Fork of Leaflet](https://maplair.org/2026/10/19/maplair-4.0.0.html) — Maplair 4.0 is a stable Leaflet fork with ES modules, tree shaking and built-in rotation, fullscreen, search, heatmap and minimap controls, plus a migration guide.
- [Leaflet issue 10435](https://github.com/Leaflet/Leaflet/issues/10435) — Leaflet's creator writes about burnout and life in Ukraine and lays out a plan for 2.0: a tree-shakeable core, a beta, removal of legacy APIs and TypeScript types generated from JSDoc.
- [Chartist 2.0](https://chartist.dev/) — The dependency-free SVG charting library styled with CSS returns with line, bar, pie and composed charts and server-side rendering to SVG strings.
- [Chartist: coming from 1.x](https://chartist.dev/docs/coming-from-1x/) — Migration notes: 1.x code keeps working on v2, new functional APIs such as `lineChart` are available, and a compat plugin covers 1.x events.
- [Pele: Mermaid Diagrams as Lightweight, Themeable SVG](https://pele.run/) — A zero-dependency Mermaid renderer from Obsidian that ships at about 230 kB against Mermaid's 1.6 MB and renders diagrams in well under a millisecond.
- [Pele playground](https://pele.run/playground) — An in-browser editor for trying diagrams and comparing Pele's output with Mermaid's.
- [rich-input](https://rich-input.netlify.app/) — A web component for GitHub-style search boxes with autocompleted keyword filters highlighted inside the field, built on `datalist`, OpaqueRange and the Custom Highlight API.
- [Chokidar](https://github.com/paulmillr/chokidar) — The file watcher used by much of the JavaScript tooling world.
- [Chokidar 6.0.0 release](https://github.com/paulmillr/chokidar/releases/tag/6.0.0) — Version 6 checks each change against the disk before reporting it, which avoids stray events after bursts of edits.
- [Happy DOM](https://github.com/capricorn86/happy-dom) — A headless browser environment written in JavaScript, widely used for tests.
- [Happy DOM v21.0.0 release](https://github.com/capricorn86/happy-dom/releases/tag/v21.0.0) — Stylesheet and iframe loading are now blocked by default.
- [p-queue](https://github.com/sindresorhus/p-queue) — A promise queue with concurrency control.
- [p-queue v10.0.0 release](https://github.com/sindresorhus/p-queue/releases/tag/v10.0.0) — Drops all dependencies and makes the queue an `EventTarget`.
- [Paper.js 0.13 release](https://github.com/paperjs/paper.js/releases/tag/v0.13.0) — The first notable Paper.js release in years.
- [Paper.js 0.14 release](https://github.com/paperjs/paper.js/releases/tag/v0.14.0) — A follow-up release shipped alongside 0.13.
- [Paper.js homepage](https://paperjs.org/) — Home of the vector graphics scripting framework for canvas.
- [Paper.js examples](https://paperjs.org/examples/) — Interactive demos of what Paper.js can draw.
- [LittleJS is 2D and 3D now](https://frankforce.com/littlejs-is-2d-and-3d-now/) — Frank Force announces that the dependency-free LittleJS engine gains a full 3D renderer next to its 2D one, along with level editors, particle effects and AI-assisted tooling.
- [Skia Canvas](https://skia-canvas.org/) — A Canvas API for Node built on Skia that exports PDF (including multi-page), SVG, PNG and JPEG and benchmarks as fast.

### Elsewhere in the ecosystem

- [Firefox 158 for developers](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/158) — MDN's release notes: Firefox now advertises JPEG XL in its default `Accept` header, supports CSS typed arithmetic, `WebTransport.getStats()` and new WebGPU features, and adds WebDriver permission controls.
- [JPEG XL vs AVIF for web use-cases](https://jakearchibald.com/2026/jpeg-xl-vs-avif/) — Jake Archibald finds AVIF usually smaller for lossy photos, illustrations and transparency and faster to decode, while JPEG XL clearly wins for lossless; he recommends AVIF 4:4:4 at high effort with JPEG XL as a fallback.
- [Procedural JPEG XL art gallery](https://jpegxl.info/art/big_gallery.html) — A gallery of 194 procedurally generated JPEG XL images from 2021 to 2025, each just a few dozen bytes, with source code for every piece.
- [NodeConf EU 2026 playlist](https://www.youtube.com/playlist?list=PLHJJhUxJCR0c) — 24 recorded talks from NodeConf EU 2026, on topics such as type safety, runtime compatibility and Node performance.
- [A common minimum Node.js subset for all runtimes](https://www.youtube.com/watch?v=cKjSAh7wuyw) — James Snell explains WinterTC's shift toward defining a minimum set of Node APIs (events, buffers, streams and so on) that every runtime should support, and calls for a shared conformance test suite.
- [Overview of V8 heap management](https://www.youtube.com/watch?v=dYvGvWPcEYk) — Caio Lima walks through how the V8 heap is laid out, its GC algorithms, how mutators interact with the GC and how to inspect the heap, based on building an allocation counter.
- [Improving the capabilities of Emscripten, WebAssembly and Rust](https://www.youtube.com/watch?v=nNlqco5xd20) — Guy Bedford on Cloudflare's Rust Workers and the work of fitting native Rust, POSIX expectations and Tokio into JavaScript's event loop.
- [/dev/null](https://dev-null.sh/) — A social network for developers that you join with GitHub, where posts read like commit messages to a shared log.

## Packages and tools

- [tsrs](https://www.npmjs.com/package/tsrs) — Rust port of the TypeScript 7 compiler, language server and API; experimental, up to 8x faster than TypeScript 7.0 and runs in WebAssembly. · area: build-tooling
- [Oxc](https://github.com/oxc-project/oxc) — Rust-based JavaScript toolchain that tsrs is heading into; a faster parser was previewed at ViteConf. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — The official TypeScript compiler; 7.0 (Go port) is the baseline tsrs is measured against. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — React full-stack framework; 16.4.1 and 15.5.28 fix two critical RCEs and a Server Actions DoS. · area: web-frameworks
- [react-server-dom-webpack](https://www.npmjs.com/package/react-server-dom-webpack) — React Server Components server bindings (with Parcel and Turbopack siblings); patched for a critical RCE in 19.0.9, 19.1.10, 19.2.9 and 19.3.1. · area: security
- [Node.js](https://nodejs.org/) — v26.12.0 loads most ES modules synchronously and stabilises the config file; v24.22.0 adds `util.throttle` and `util.debounce`; security releases for 26.x, 24.x and 22.x. · area: runtime
- [Bun](https://bun.com/) — All-in-one runtime; a draft PR adds `bun build --compile --aot` for binaries with no JIT or bytecode. · area: runtime
- [astro](https://www.npmjs.com/package/astro) — Content-focused web framework; 7.4 adds `astro build --timings` and experimental parallel prerendering. · area: web-frameworks
- [react-router](https://www.npmjs.com/package/react-router) — React routing library; 8.5 defers to React's `ViewTransition` and adds an experimental API-only mode. · area: web-frameworks
- [@chenglou/pretext](https://www.npmjs.com/package/@chenglou/pretext) — DOM-free multiline text layout; 1.0 ports browser line breakers for closer-matching results. · area: frontend-ui
- [react-native](https://www.npmjs.com/package/react-native) — Framework for native apps with React; version 0.88 released. · area: frontend-ui
- [elysia](https://www.npmjs.com/package/elysia) — Bun-first TypeScript web framework; 2.0 reaches release candidate. · area: web-frameworks
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 10.13 released. · area: build-tooling
- [tsup](https://www.npmjs.com/package/tsup) — esbuild-based TypeScript library bundler; 9.0 released. · area: build-tooling
- [vuetify](https://www.npmjs.com/package/vuetify) — Material component framework for Vue; 4.3 released. · area: frontend-ui
- [prettier](https://www.npmjs.com/package/prettier) — Code formatter shown to be trickable into changing a script's behaviour. · area: build-tooling
- [terser](https://www.npmjs.com/package/terser) — JavaScript minifier, one of the processors in the divergence research. · area: build-tooling
- [webcrack](https://www.npmjs.com/package/webcrack) — Deobfuscator and unbundler, also fooled by the divergence techniques. · area: security
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool and dev server; ViteConf 2026 replay is out. · area: build-tooling
- [void](https://www.npmjs.com/package/void) — The Vite team's full-stack framework and deploy CLI for Cloudflare Workers, now open source. · area: devops-infra
- [vitest](https://www.npmjs.com/package/vitest) — Vite-native test runner; Miro moved 70,000 tests to it, and Vitest 5 was previewed at ViteConf. · area: testing
- [jest](https://www.npmjs.com/package/jest) — The test runner Miro migrated away from. · area: testing
- [zod](https://www.npmjs.com/package/zod) — TypeScript-first schema validation; moving from 3 to 4.5 cut one company's worker CPU by about a third. · area: data-validation
- [maplair](https://www.npmjs.com/package/maplair) — Batteries-included, tree-shakeable Leaflet fork; 4.0 adds rotation, fullscreen, search and heatmaps. · area: frontend-ui
- [leaflet](https://www.npmjs.com/package/leaflet) — Interactive maps library; its creator posted a plan to ship 2.0. · area: frontend-ui
- [chartist](https://www.npmjs.com/package/chartist) — CSS-styled SVG charts; 2.0 brings a composable API, SSR to SVG and terminal charts. · area: frontend-ui
- [pele](https://www.npmjs.com/package/pele) — Zero-dependency Mermaid renderer that outputs themeable SVG at about a sixth of Mermaid's size. · area: frontend-ui
- [rich-input](https://www.npmjs.com/package/rich-input) — Web component for GitHub-style search inputs with autocompleted, highlighted filters. · area: frontend-ui
- [chokidar](https://www.npmjs.com/package/chokidar) — File watcher; 6.0 verifies changes against the disk before emitting events. · area: utilities
- [happy-dom](https://www.npmjs.com/package/happy-dom) — Headless DOM for tests; 21.0 blocks stylesheet and iframe loading by default. · area: testing
- [p-queue](https://www.npmjs.com/package/p-queue) — Promise queue with concurrency control; 10.0 is dependency-free and an `EventTarget`. · area: utilities
- [paper](https://www.npmjs.com/package/paper) — Paper.js vector graphics scripting for canvas; 0.13 and 0.14 are its first notable releases in years. · area: frontend-ui
- [littlejsengine](https://www.npmjs.com/package/littlejsengine) — Dependency-free HTML5 game engine; 1.27 adds 3D rendering. · area: frontend-ui
- [skia-canvas](https://www.npmjs.com/package/skia-canvas) — Canvas API for Node built on Skia; 4.0 released. · area: utilities

## Worth learning next

- Planning Node.js security-release upgrades across LTS lines in Docker base images
- Measuring runtime validation overhead (Zod) in hot Node.js API paths

## Source

- Issue on the web: https://javascriptweekly.com/issues/807
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15a89aa8e82645)
