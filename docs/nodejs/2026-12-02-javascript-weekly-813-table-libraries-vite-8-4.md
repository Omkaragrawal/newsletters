---
title: "A month with JavaScript off by default (JavaScript Weekly #813)"
source: "JavaScript Weekly"
date: 2026-12-02
topic: nodejs
tags: [javascript, node-releases, npm, supply-chain, aws-lambda, tooling]
link: "https://javascriptweekly.com/issues/813"
gmail_thread: "1a232ea72be45e2b"
---

## Summary

Weekly JavaScript digest. For a Node.js backend engineer, the most relevant items are Node.js LTS releases (v26.14 and v24.23), AWS Lambda adding a managed Node.js 26 runtime, npm batch approval for staged package releases, and a reminder that `npm audit` can miss vendored dependencies. It also covers a benchmark of JS table libraries up to 500K rows, Vite 8.4's dev-server file allow-list, Vercel's Eve 1.0 agent framework, and an experiment finding that TypeScript did not help coding agents solve more issues than plain JavaScript.

## Key takeaways

- Node.js v26.14.0 LTS adds `fs.mkstemp()`, `subprocess.timedOut`, and mock and promise helpers for the built-in test runner; v24.23.0 LTS also shipped.
- AWS Lambda now offers Node.js 26 as a managed runtime, bringing the Temporal API to serverless functions.
- npm can now batch-approve several staged package releases with one 2FA approval, which helps maintainers of related packages.
- `npm audit` can report zero vulnerabilities on apps that vendor dependencies, because vendored code is not inspected, so do not treat a clean audit as complete supply-chain coverage.
- Vite 8.4 adds an opt-in allow-list for files the dev server may serve, planned as the default in the next major; a reported checkout skimmer exfiltrated card data over WebRTC data channels.
- An Evil Martians benchmark found coding agents solved JavaScript issues about as well as TypeScript ones, with type errors costing under 1% of agent time.

## Links

### Lead stories

- [JavaScript table library bakeoff](https://tables.datahub.io/) — An interactive test bench that runs nine table and grid options at sizes from 1,000 to 500,000 rows and suggests which to use for which job.
- [AG Grid](https://www.ag-grid.com/) — Feature-rich data grid with a free Community edition and a paid Enterprise tier.
- [TanStack Table](https://tanstack.com/table/latest) — Headless table logic that leaves all rendering to you.
- [Bakeoff write-up](https://datahub.io/blog/javascript-table-library-bakeoff) — Raw speed did not separate the field (five grids rendered 500k rows in 17 to 233 ms); the picks are a plain table for small data, AG Grid Community for big data, Tabulator for editing and TanStack Table plus a virtualizer for custom UIs.
- [Hammerspoon 2](https://www.hammerspoon.org/) — The macOS automation tool is rewritten to use JavaScript instead of Lua; it is in beta and needs macOS 27 or later.
- [Hammerspoon 2 getting started](https://www.hammerspoon.org/2/main/js/getting-started.html) — Covers the init.js config file, hotkeys, watchers, Promise-based APIs, window control and the rules for keeping objects alive.

### In brief

- [npm batch approval for staged packages](https://github.blog/changelog/2026-11-30-npm-batch-approval-releases-for-staged-packages/) — Maintainers can approve a staged batch of releases (one version per package) with a single 2FA prompt, avoiding half-published monorepos.
- [AST Explorer](https://ast-explorer.dev/) — A web tool for pasting code and inspecting the syntax tree different parsers produce.
- [Black Friday WebRTC skimmer](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer) — A skimmer that sent stolen card and contact details over WebRTC was found on several fashion and luggage retail sites and removed by Nov 24-25; the advice is a strict connect-src policy.
- [AWS Lambda adds Node.js 26](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-nodejs-26/) — Node 26 is available as a managed runtime and base container image, supported until April 2029.

### Releases

- [Vite 8.4](https://vite.dev/blog/announcing-vite8-4) — Adds an allow-list check for served files, retries for failed dynamic imports, subpath imports in CSS url(), detection of duplicate dev servers, Wasm source phase imports and experimental bundled SSR in dev.
- [Rslib 1.1](https://rslib.rs/blog/v1-1) — Generates the exports field automatically, supports TypeScript 7.1, adds Rspack runtime mode and caching, and uses SWC Next for 60 to 70% faster rewriting.
- [Node.js v26.14.0](https://nodejs.org/en/blog/release/v26.14.0) — Adds subprocess.timedOut, fs.mkstemp(), zlib.crc32c, an experimental flag to strip types from private modules, a faster AbortSignal and new mock helpers in the test runner.
- [Node.js v24.23.0](https://nodejs.org/en/blog/release/v24.23.0) — Brings Buffer.stringLength, Buffer.isLatin1, http.isValidHeaderName and isValidHeaderValue, histogram diff and snapshot, stable process.ref/unref, a coverage flag for untested files and tier 2 Alpine support.
- [ESLint 10.16](https://eslint.org/blog/2026/11/eslint-v10.16.0-released/) — Config merging is about twice as fast, and three core rules (no-new-native-nonconstructor, no-eq-null, eqeqeq) gain suggestions.
- [GTKX 2.0](https://gtkx.dev/blog/gtkx-2-0) — Renders React and TypeScript apps to native GTK and Adwaita widgets on Linux through Node, now using Adwaita by default with a Storybook-style explorer and an upgrade command.
- [Capacitor 9](https://capacitorjs.com/docs/updating/9-0) — Upgrade guide: run npx cap migrate, and expect to need Node 24+, Xcode 27 and Android Studio 2026.1.4 or later.
- [Cypress 16.4](https://docs.cypress.io/app/references/changelog#16-4-0) — cypress open gains a headless mode used by the cypress tap workflow, and the webpack dev server moves to version 6.
- [Nx 24.1](https://github.com/nrwl/nx/releases/tag/24.1.0) — Adds SSR serving from the Angular Rspack dev server, makes ESLint 10 the default, supports NestJS 12 and Nx Cloud CI, and ships many fixes and dependency security patches.

### Articles and videos

- [Rich Harris: Unfinished Business](https://www.youtube.com/watch?v=v83Nh7EYJZg) — A 34-minute Svelte Summit keynote from Ljubljana on ten years of Svelte, async Svelte, devtools, custom renderers and the community.
- [Ten years of Svelte](https://svelte.dev/blog/ten-years-of-svelte) — The Svelte team recaps the Summit announcements: custom renderers, async Svelte, rsvelte, Svelte as a core Storybook framework and mdsvex 1.0.
- [Svelte Summit 2026 playlist](https://www.youtube.com/playlist?list=PLCozz57whqLI) — All 13 recorded talks from the Summit.
- [Svelte without the DOM](https://www.youtube.com/watch?v=oV6orVOGL68) — Stanislav Khromov's 38-minute talk on building custom renderers, running Svelte on unusual devices and making desktop apps with GPUI.
- [Svelte and oxc](https://www.youtube.com/watch?v=MBTuJVnOtM8) — Yuichiro Yamashita's 33-minute talk on where Svelte tooling on the Rust-based oxc stands today and where it could go.
- [No JavaScript November](https://dbushell.com/2026/11/30/no-javascript-november-challenge/) — After a month with JavaScript off by default, most sites were unusable, with the BBC and The Guardian as notable exceptions, and the author turned it back on at the end.
- [How Datasette Lite works](https://simonwillison.net/2026/Nov/17/datasette-lite/) — Datasette runs in the browser through Pyodide and Wasm, with a service worker relaying page requests to a Web Worker for each session.
- [MDN: Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API) — Reference for service workers as network proxies, their lifecycle and caching strategies.
- [Datasette](https://datasette.io/) — The tool for exploring and publishing data with an automatic JSON API.
- [Type errors cost our coding agents under 1% of their time](https://evilmartians.com/chronicles/type-errors-cost-our-coding-agents-under-one-percent-of-their-time) — Across three benchmarks at matched difficulty, agents did no better in TypeScript than JavaScript, and type-checker feedback did not help.
- [How I made a 3D game in 1KB of JavaScript](https://www.youtube.com/watch?v=rFjkGBYDIP0) — Frank Force spends 17 minutes building Skydreams, the 1,019-byte endless arcade game that won JS1024 2026, step by step from a flat grid to physics.
- [Skydreams](https://js1024.fun/demos/2026/25/bar) — The playable canvas demo.
- [js1024](https://js1024.fun/) — The contest for JavaScript and GLSL programs of 1,024 bytes or less.
- [Is npm audit hiding vulnerabilities?](https://www.zachleat.com/web/npm-audit-report/) — Dependencies vendored inside a package, such as under next/dist/compiled, are invisible to npm audit, and Vite has the same pattern.
- [The Googlebot 249-file rendering limit](https://www.fullstackoptimization.com/a/googlebot-249-file-rendering-limit) — The cap affects Google's testing tools such as URL Inspection and the Rich Results test, not production Googlebot.

### Code and tools

- [eve 1.0](https://vercel.com/blog/eve-is-now-generally-available) — Vercel's open-source agent framework reaches general availability with memory, OpenTelemetry, extensions, multiplayer sessions and a coding extension.
- [Hotkey](https://github.com/github/hotkey) — GitHub's small library that binds keyboard shortcuts declared with a data-hotkey attribute via install().
- [Hotkey 4.0](https://github.com/github/hotkey/releases/tag/v4.0.0) — The new major mainly improves how macOS key combinations are normalized.
- [rsvelte](https://baseballyama.github.io/rsvelte/) — An experimental Rust toolchain that lints, formats and type checks Svelte 5 runes code; Svelte 4 is not supported.
- [typestrip](https://tangled.org/nibling.dev/typestrip#typestrip) — A WebAssembly type stripper compiled from the Zena language that replaces types with whitespace and can optionally downlevel enums.
- [ts-blank-space](https://github.com/bloomberg/ts-blank-space) — Bloomberg's tool that strips TypeScript types to whitespace using the TypeScript parser, so positions stay the same and no source maps are needed.
- [Leaflet.markercluster 2.0](https://github.com/Leaflet/Leaflet.markercluster/releases/tag/v2.0.0) — Supports Leaflet 1.9 and 2.0 from one ESM package with types, loads markers about twice as fast with a third less memory, and drops IE and the global L.MarkerClusterGroup.
- [Leaflet](https://leafletjs.com/) — The lightweight open-source library for interactive maps.
- [pnpm 12.25](https://pnpm.io/blog/releases/12.25.0) — Can install Rust crates globally with a crate: prefix, run them with pnx, and includes security fixes.
- [pnpm 12.24](https://pnpm.io/blog/releases/12.24.0) — pnpm audit now reports deprecations and engine mismatches with a summary, and a tarball extraction security issue is fixed.
- [AnalogJS 3.0](https://dev.to/analogjs/announcing-analogjs-30-146n) — The Angular meta-framework moves to composable Vite plugins and Nitro v3, lets you bring your own server (Express, NestJS, Fastify, Hono) and needs Angular 20 or later.
- [d3-dag](https://github.com/erikbrinkman/d3-dag) — TypeScript layout algorithms (Sugiyama, Zherebko, grid) for drawing directed acyclic graphs; the repo page did not yet describe the 2.0 changes.
- [Pinia Colada](https://github.com/posva/pinia-colada) — Data fetching for Vue built on Pinia, with useQuery, useMutation, caching and optimistic updates; the repo page did not detail 2.0.
- [flatted](https://github.com/WebReflection/flatted) — A tiny, fast JSON parser and serializer that handles circular references; the repo page did not describe 3.5.
- [luma.gl](https://github.com/visgl/luma.gl) — A modular WebGPU and WebGL 2 graphics toolkit behind deck.gl and kepler.gl; the repo page did not describe version 10.

### Advent of Code

- [Advent of Code 2026](https://adventofcode.com/) — The annual programming puzzle calendar, which runs for 12 days this year.
- [r/adventofcode](https://www.reddit.com/r/adventofcode/) — The community subreddit for sharing solutions and visualizations. (not read: failed)
- [Past events](https://adventofcode.com/2026/events) — Links to every Advent of Code from 2015 to 2026.
- [2024 Day 21: Keypad Conundrum](https://adventofcode.com/2024/day/21) — A past puzzle about chains of robots typing on keypads, where you find the shortest button sequences.

## Packages and tools

- [ag-grid-community](https://www.npmjs.com/package/ag-grid-community) — Data grid, picked in the bakeoff for large datasets · area: frontend-ui
- [@tanstack/react-table](https://www.npmjs.com/package/@tanstack/react-table) — Headless table logic, picked for custom UIs with a virtualizer · area: frontend-ui
- [tabulator-tables](https://www.npmjs.com/package/tabulator-tables) — Interactive table library, picked in the bakeoff for editable tables · area: frontend-ui
- [Hammerspoon 2](https://www.hammerspoon.org/) — macOS automation tool, now scripted in JavaScript instead of Lua (beta) · area: utilities
- [AST Explorer](https://ast-explorer.dev/) — Web tool for inspecting syntax trees from many parsers · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Dev server and bundler; 8.4 adds dynamic import retries and a stricter file serve check · area: build-tooling
- [@rslib/core](https://www.npmjs.com/package/@rslib/core) — Rspack-based library build tool; 1.1 generates the exports field and supports TS 7.1 · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; v26.14.0 adds fs.mkstemp() and zlib.crc32c, v24.23.0 adds Buffer.stringLength · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 10.16 merges configs about twice as fast and adds rule suggestions · area: build-tooling
- [GTKX](https://gtkx.dev/) — React renderer for native GTK and Adwaita apps on Linux; 2.0 defaults to Adwaita · area: frontend-ui
- [@capacitor/core](https://www.npmjs.com/package/@capacitor/core) — Cross-platform native runtime for web apps; 9 needs Node 24+ and Xcode 27 · area: frontend-ui
- [cypress](https://www.npmjs.com/package/cypress) — End-to-end testing; 16.4 adds headless cypress open and webpack-dev-server 6 · area: testing
- [nx](https://www.npmjs.com/package/nx) — Monorepo build system; 24.1 defaults to ESLint 10 and supports NestJS 12 · area: build-tooling
- [svelte](https://www.npmjs.com/package/svelte) — UI compiler; Summit news covers custom renderers and async Svelte · area: web-frameworks
- [mdsvex](https://www.npmjs.com/package/mdsvex) — Markdown preprocessor for Svelte, reaching 1.0 per the Summit recap · area: frontend-ui
- [Datasette](https://datasette.io/) — Tool for exploring and publishing data, which also runs in the browser as Datasette Lite · area: databases-orms
- [eve](https://vercel.com/blog/eve-is-now-generally-available) — Vercel's open-source agent framework, now generally available · area: ai-llm
- [@github/hotkey](https://www.npmjs.com/package/@github/hotkey) — Declarative keyboard shortcuts; 4.0 improves macOS key normalization · area: frontend-ui
- [rsvelte](https://baseballyama.github.io/rsvelte/) — Experimental Rust lint, format and type check tooling for Svelte 5 · area: build-tooling
- [typestrip](https://tangled.org/nibling.dev/typestrip#typestrip) — Wasm TypeScript type stripper with optional enum downleveling · area: build-tooling
- [ts-blank-space](https://www.npmjs.com/package/ts-blank-space) — Strips TypeScript types to whitespace so no source maps are needed · area: build-tooling
- [leaflet.markercluster](https://www.npmjs.com/package/leaflet.markercluster) — Marker clustering for Leaflet; 2.0 is ESM with types and supports Leaflet 2.0 · area: frontend-ui
- [leaflet](https://www.npmjs.com/package/leaflet) — Interactive map library · area: frontend-ui
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 12.25 installs Rust crates, 12.24 improves pnpm audit · area: build-tooling
- [@analogjs/platform](https://www.npmjs.com/package/@analogjs/platform) — Angular meta-framework; 3.0 moves to composable Vite plugins and Nitro v3 · area: web-frameworks
- [d3-dag](https://www.npmjs.com/package/d3-dag) — Layout algorithms for directed acyclic graphs; 2.0 released · area: frontend-ui
- [@pinia/colada](https://www.npmjs.com/package/@pinia/colada) — Vue data fetching layer on Pinia; 2.0 released · area: frontend-ui
- [flatted](https://www.npmjs.com/package/flatted) — Circular-safe JSON serializer; 3.5 released · area: utilities
- [@luma.gl/core](https://www.npmjs.com/package/@luma.gl/core) — WebGPU and WebGL 2 graphics toolkit; version 10 released · area: frontend-ui

## Worth learning next

- The Node.js built-in test runner's mocking APIs as a replacement for Jest in backend services.
- Supply-chain hardening for Node services: lockfile auditing, vendored code scanning and staged npm publishing.

## Source

- Issue on the web: https://javascriptweekly.com/issues/813
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a232ea72be45e2b)
