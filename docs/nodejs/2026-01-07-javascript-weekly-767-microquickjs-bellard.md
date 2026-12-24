---
title: "JavaScript Weekly #767: A new JavaScript engine from Fabrice Bellard"
source: "JavaScript Weekly"
date: 2026-01-07
topic: nodejs
tags: [javascript-engines, pnpm, supply-chain-security, typescript, year-in-review, weekly-digest]
link: "https://javascriptweekly.com/issues/767"
gmail_thread: "19b94a86851e2587"
---

## Summary

The first JavaScript Weekly of 2026 (now on Tuesdays) leads with the 2025 JavaScript Rising Stars (n8n first, React Bits second, shadcn/ui third) and MicroQuickJS, Fabrice Bellard's new engine for embedded systems that runs in about 10 KB of RAM. Other items: pnpm's security-focused 2025 and its 10.27 release, compiling JavaScript to C with Static Hermes to call it from Rust, a TypeScript monorepo performance case study that cut type-check time 83%, streaming JSON in 200 lines, signals versus query-based compilers, the nine levels of JavaScript dependency hell, and releases from Prisma, Deno, Middy, k6, NATS.js, Bruno and others. Year-in-review pieces on databases (Andy Pavlo) and LLMs (Simon Willison) round it out.

## Key takeaways

- MicroQuickJS runs JavaScript in about 10 KB of RAM and 100 KB of ROM: a near-ES5 subset in a stricter mode (no `with`, no array holes, no direct `eval`, no boxed primitives), a tracing compacting GC instead of reference counting, a VM that does not use the C stack, and UTF-8 strings.
- pnpm v10 is "secure by default": dependency lifecycle scripts don't run unless allowed (`allowBuilds`), and `minimumReleaseAge`, `trustPolicy: no-downgrade` and `blockExoticSubdeps` stop fresh or suspicious packages; 10.27 adds `trustPolicyIgnoreAfter` so old packages skip trust checks.
- Debug slow TypeScript with `tsc --extendedDiagnostics` for a baseline and `tsc --generateTrace` plus `@typescript/analyze-trace` to find hot files; one Kysely helper with heavy inference took about 80 s, and inlining it plus removing barrel files and cycles cut check time from 226 s to 38 s and memory by half.
- Static Hermes can compile a bundled JS function to C (`shermes -O -c -exported-unit=<name>`) and Rust can call it via FFI, avoiding the roughly 7x overhead Devon Govett measured with Node via napi; Node built-ins are not available, so code must be bundled and shimmed.
- Streaming JSON pattern: the server replaces slow values with placeholder IDs and later sends each resolved value as an NDJSON chunk; the client turns placeholders into promises so the UI renders early.
- Signals push changes eagerly for glitch-free UI, while query-based compilers (salsa style) pull lazily: pure queries plus a global revision counter let results be cached and re-verified only on demand.
- Middy 7 (Lambda middleware) supports Durable Functions, replaces `streamifyResponse` with `executionMode`, and drops Node.js 20 (Node 24 recommended).

## Links

### Top stories

- [The 2025 JavaScript Rising Stars](https://risingstars.js.org/2025/en) — Annual GitHub-stars ranking: n8n first overall (112k+ stars) ahead of React Bits, shadcn/ui, Excalidraw and Supabase; Motia leads back-end/full-stack, Bun leads tooling (then Vite and Biome), and Stagehand leads testing ahead of Playwright.
- [n8n](https://n8n.io/) — Workflow automation and AI agent platform with both a visual builder and code.
- [React Bits](https://reactbits.dev/) — Free collection of animated React components you can customise and copy.
- [MicroQuickJS README](https://github.com/bellard/mquickjs/blob/main/README.md) — Bellard's embedded engine: 10 KB RAM, about 100 KB ROM, ES5-like strict subset, tracing compacting GC and UTF-8 strings, with speed comparable to QuickJS.
- [Fabrice Bellard's home page](https://bellard.org/) — Index of Bellard's projects (FFmpeg, QEMU, QuickJS and more). (not read: failed)
- [QuickJS](https://bellard.org/quickjs/) — Bellard's small embeddable engine, which now implements ES2025.
- [Hacker News discussion of MicroQuickJS](https://news.ycombinator.com/item?id=46367224) — A rich thread where Redis creator Salvatore Sanfilippo said Redis would have used JavaScript instead of Lua for scripting if this engine had existed in 2010. (not read: failed)

### In brief

- [pnpm in 2025](https://pnpm.io/blog/2025/12/29/pnpm-in-2025) — The year's theme was security by default (blocked lifecycle scripts, `allowBuilds`, `minimumReleaseAge`, trust policy, `blockExoticSubdeps`), plus a global virtual store, native JSR support, config dependencies and runtime management for Node, Deno and Bun via `devEngines.runtime`; v11 work has started.
- [JavaScript Weekly #766](https://javascriptweekly.com/issues/766) — The 2025 finale: a month-by-month review (Bun 1.2, TypeScript 5.8/5.9, Vite 7, React Compiler 1.0, supply-chain attacks, the React Foundation) and the year's ten most-clicked links.
- [Announcing WebF](https://openwebf.com/en/blog/announcing-webf) — A WHATWG-style web runtime (HTML, CSS, DOM, JS) inside Flutter, so React or Vue code can run in Flutter apps, with a preloaded engine for fast start and Flutter rendering.

### Releases

- [pnpm 10.27](https://pnpm.io/blog/releases/10.27) — Adds `trustPolicyIgnoreAfter` and a project registry so `pnpm store prune` can safely clean the global virtual store.
- [Ink](https://github.com/vadimdemedes/ink) — React renderer for CLI apps with Yoga-powered flexbox layout, used by Claude Code and Gemini CLI.
- [Color.js v0.6.0](https://github.com/color-js/color.js/releases/tag/v0.6.0) — "none" values become `null` instead of `NaN`, colours serialise back in their parsed format, new colour spaces and a `tryColor()` helper.
- [Prisma 7.2.0](https://github.com/prisma/prisma/releases/tag/7.2.0) — Adds a SQL commenter plugin for query insights, a `--url` flag for `db pull`/`db push`/`migrate dev`, `prisma generate` without a database URL, and Bun-aware `prisma init`.
- [Deno 2.6.4](https://github.com/denoland/deno/releases/tag/v2.6.4) — Bug-fix release touching compile, Node compatibility, WebSockets, installs, WebGPU and URLPattern.

### Articles and videos

- [How to Compile JavaScript to C with Static Hermes](https://devongovett.me/blog/static-hermes.html) — Parcel's creator compiles a self-contained JS bundle (Less) to C with Static Hermes, wraps it in C++ and calls it from Rust over FFI; React Compiler did not work yet.
- [Build a Dinosaur Runner Game with Deno, part 1](https://deno.com/blog/build-a-game-with-deno-1) — Sets up an Oak server with static files and a health route and deploys it to Deno Deploy; later parts add the game loop, collisions, leaderboards, profiles and observability.
- [Build a Dinosaur Runner Game with Deno, part 2](https://deno.com/blog/build-a-game-with-deno-2) — Next part of the series, adding the game loop, canvas and controls. (not read: failed)
- [Build a Dinosaur Runner Game with Deno, part 3](https://deno.com/blog/build-a-game-with-deno-3) — Adds obstacles and collision detection. (not read: failed)
- [Fixing TypeScript Performance Problems: A Case Study](https://www.viget.com/articles/fixing-typescript-performance-problems) — A seven-package monorepo traced an 80-second file to Kysely helper inference; inlining queries and removing barrels and circular imports cut check time 83%, build time 79% and memory 50%.
- [Why Object of Arrays (SoA Pattern) Beat Interleaved Arrays](https://www.royalbhati.com/posts/js-array-vs-typedarray) — A JavaScript performance investigation into struct-of-arrays layouts versus interleaved arrays and typed arrays. (not read: failed)
- [Brendan Eich warns against rushed web UX over native](https://www.windowslatest.com/2025/12/27/javascript-creator-warns-against-rushed-web-ux-over-native-as-windows-11-leans-harder-on-webview2-and-electron/) — As Windows 11 leans on WebView2 and Electron, Eich says web apps can be done right but rushed ones bring bloat, and ties the trend to subscription incentives.
- [Implementing Streaming JSON in Just 200 Lines of JavaScript](https://krasimirtsonev.com/blog/article/streaming-json-in-just-200-lines-of-javascript) — Placeholders plus NDJSON chunks over a chunked HTTP response, resolved as promises on the client.
- [Signals vs Query-Based Compilers](https://marvinh.dev/blog/signals-vs-query-based-compilers/) — Compares push-then-pull signals with demand-driven compiler queries and their shared building blocks.
- [The Nine Levels of JavaScript Dependency Hell](https://nesbitt.io/2026/01/05/the-nine-levels-of-javascript-dependency-hell.html) — From no package manager through tiny packages, bloated trees, version conflicts, update churn, competing lockfiles and noisy audits to worm-style supply-chain attacks and AI agents installing invented packages; each fix creates the next problem.
- [Pixel-to-Voxel Video Drop Effect with Three.js and Rapier](https://tympanus.net/codrops/2026/01/05/how-to-create-a-pixel-to-voxel-video-drop-effect-with-three-js-and-rapier/) — Splits a video into tiles, extrudes them into voxels with a GLSL ripple on an InstancedMesh, and drops them with Rapier physics.

### Code and tools

- [Schedule-X](https://schedule-x.dev/) — Event calendar with drag and drop and React, Vue, Angular and Svelte integrations ([repo](https://github.com/schedule-x/schedule-x): MIT, positioned as a FullCalendar alternative).
- [jsPDF](https://github.com/parallax/jsPDF) — Client-side PDF generation with "compat" and "advanced" API modes; the repo page doesn't describe the 4.0 changes.
- [Bruno](https://www.usebruno.com/) — Open-source API client for REST, GraphQL, gRPC and WebSocket that stores collections as plain files in git, with no account or cloud sync ([repo](https://github.com/usebruno/bruno)).
- [JoltPhysics.js](https://github.com/jrouwe/JoltPhysics.js) — Emscripten port of the Jolt physics engine, published on npm.
- [ChordSheetJS](https://github.com/martijnversluis/ChordSheetJS) — Parses chord sheets and outputs ChordPro, text or HTML.
- [Middy 6 to 7 upgrade guide](https://middy.js.org/docs/upgrade/6-7/) — Durable Functions support, `executionMode` replacing `streamifyResponse`, router and header changes, Node 20 dropped.
- [PlayCanvas model viewer](https://github.com/playcanvas/model-viewer) — glTF 2.0 viewer that also renders 3D Gaussian splats.
- [k6 v1.5.0](https://github.com/grafana/k6/releases/tag/v1.5.0) — New browser-module methods, WebSocket close codes, URL-based secret sources and a machine-readable summary; the experimental Redis module and FID are deprecated.
- [Recharts v3.6.0](https://github.com/recharts/recharts/releases/tag/v3.6.0) — Adds a `BarStack` component and ranged stacked bars, and moves to Node 24.
- [NATS.js](https://github.com/nats-io/nats.js) — NATS client for Node, Bun, Deno and browsers, split into core, JetStream, KV, Object Store and Services modules with per-runtime transports.

### Elsewhere

- [Introducing CSS Grid Lanes](https://webkit.org/blog/17660/introducing-css-grid-lanes/) — Native masonry layout via `display: grid-lanes` with `grid-template-columns` or rows, in Safari Technology Preview.
- [21 Lessons from 14 Years at Google](https://addyosmani.com/blog/21-lessons/) — Addy Osmani: start from user problems, value alignment over winning arguments, prefer clarity to cleverness, remove work before adding complexity, and ship early to learn.
- [Databases in 2025: A Year in Review](https://www.cs.cmu.edu/~pavlo/blog/2026/01/2025-databases-retrospective.html) — Postgres dominance (Databricks bought Neon, Snowflake bought Crunchy Data, Microsoft HorizonDB, sharding projects Multigres, Neki and PgDog), MCP servers from nearly every vendor, and consolidation (IBM-DataStax, IBM-Confluent, Salesforce-Informatica).
- [2025: The year in LLMs](https://simonwillison.net/2025/Dec/31/the-year-in-llms/) — Reasoning models driving tools, the rise of coding agents led by Claude Code, strong Chinese open-weight models, and $200/month plans for heavy agent use.
- [Web development is fun again](https://ma.ttias.be/web-development-is-fun-again/) — Full-stack web work had grown too big for one person; AI tools let the author go from idea to running app alone again.
- [Ultimate Linux](https://github.com/popovicu/ultimate-linux) — A libc-less micro distro whose shell is JavaScript compiled to C with QuickJS's `qjsc`, statically linked with musl and run as PID 1.

## Packages and tools

- [MicroQuickJS](https://github.com/bellard/mquickjs) — Tiny embeddable JS engine for microcontrollers (10 KB RAM, ES5-like subset). · area: runtime
- [QuickJS](https://bellard.org/quickjs/) — Small embeddable JS engine implementing ES2025. · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 10.27 adds `trustPolicyIgnoreAfter` and safe store pruning. · area: build-tooling
- [Static Hermes](https://github.com/facebook/hermes) — Hermes ahead-of-time compiler that can emit C from JavaScript. · area: runtime
- [ink](https://www.npmjs.com/package/ink) — React for interactive CLI apps (6.6 released). · area: cli-terminal
- [colorjs.io](https://www.npmjs.com/package/colorjs.io) — Colour conversion and manipulation; v0.6 switches "none" to null. · area: utilities
- [prisma](https://www.npmjs.com/package/prisma) — TypeScript ORM; 7.2 adds a SQL commenter plugin and `--url` flags. · area: databases-orms
- [Deno](https://deno.com) — JS/TS runtime; 2.6.4 is a bug-fix release. · area: runtime
- [@typescript/analyze-trace](https://www.npmjs.com/package/@typescript/analyze-trace) — Analyses `tsc --generateTrace` output to find slow type-checking hot spots. · area: build-tooling
- [Kysely](https://www.npmjs.com/package/kysely) — Type-safe SQL query builder whose heavy inference caused the slow file in the case study. · area: databases-orms
- [Oak](https://jsr.io/@oak/oak) — Middleware framework for Deno used in the game series. · area: web-frameworks
- [@schedule-x/calendar](https://www.npmjs.com/package/@schedule-x/calendar) — Material design event calendar and date picker (3.6). · area: frontend-ui
- [jspdf](https://www.npmjs.com/package/jspdf) — Client-side PDF generation (4.0). · area: utilities
- [Bruno](https://github.com/usebruno/bruno) — Git-friendly open-source API client (3.0 redesign with workspaces). · area: http-networking
- [jolt-physics](https://www.npmjs.com/package/jolt-physics) — JoltPhysics.js 1.0, Jolt physics via Emscripten. · area: frontend-ui
- [chordsheetjs](https://www.npmjs.com/package/chordsheetjs) — Chord sheet parsing and formatting (13.0). · area: utilities
- [@middy/core](https://www.npmjs.com/package/@middy/core) — Middleware engine for AWS Lambda; 7.0 adds Durable Functions support. · area: web-frameworks
- [PlayCanvas model viewer](https://github.com/playcanvas/model-viewer) — glTF and PLY viewer (5.8). · area: frontend-ui
- [k6](https://github.com/grafana/k6) — Go plus JavaScript load-testing tool (1.5). · area: testing
- [recharts](https://www.npmjs.com/package/recharts) — React charting library (3.6, new `BarStack`). · area: frontend-ui
- [@nats-io/transport-node](https://www.npmjs.com/package/@nats-io/transport-node) — NATS.js 3.3 Node transport for the NATS messaging system. · area: messaging-queues
- [Rapier](https://rapier.rs) — Physics engine with JS bindings used for the voxel effect. · area: frontend-ui
- [Three.js](https://www.npmjs.com/package/three) — WebGL 3D library. · area: frontend-ui
- [WebF](https://openwebf.com) — Web runtime for Flutter apps. · area: frontend-ui
- [n8n](https://n8n.io) — Workflow automation and AI agent builder, top Rising Star of 2025. · area: ai-llm

## Worth learning next

- Turn on pnpm's `minimumReleaseAge` and trust policy in a Node.js service and see which dependencies trip it.
- Profile your own TypeScript build with `tsc --extendedDiagnostics` and `--generateTrace`, especially around query-builder or ORM helper types.
- Try the streaming JSON (placeholder plus NDJSON) pattern for a slow aggregate endpoint.

## Source

- Issue on the web: https://javascriptweekly.com/issues/767
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b94a86851e2587)
