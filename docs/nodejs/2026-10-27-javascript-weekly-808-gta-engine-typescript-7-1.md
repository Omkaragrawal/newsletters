---
title: "Rebuilding the original GTA engine in JavaScript"
source: "JavaScript Weekly"
date: 2026-10-27
topic: nodejs
tags: [javascript-weekly, typescript, security-releases, npm, nodejs-releases]
link: "https://javascriptweekly.com/issues/808"
gmail_thread: "1a17e8b975238da2"
---

## Summary

JavaScript Weekly #808 headlines a JS/WebGL reimplementation of the 1997 GTA engine, but the parts that matter for backend work are the Node.js security releases fixing ten CVEs including the "Node2Shell" Brotli RCE (with exploit traffic now seen in the wild), TypeScript 7.1 beta, TanStack AI 1.0, and Verdaccio 7's staged publishing. It also covers Bun's new formatter, a usable implementation of the TC39 shared structs proposal, and how Sentry removed 28,000 lines of dead code with Knip.

## Key takeaways

- Patch now: Node v26.12.1, v24.22.1 and v22.23.4 fix ten CVEs; "Node2Shell" (Brotli decoder) can give RCE when an app decompresses attacker-supplied data. The bug is in Google's Brotli library, so bundled copies elsewhere need patching too. Node 26 becomes LTS the next day.
- TypeScript 7.1 beta: a programmatic API, "content mappers" to type-check code embedded in Vue/Svelte/Astro/CSS modules/.graphql files (TS 7 ignores tsserver plugins), source phase imports and `--target es2026`.
- TanStack AI 1.0: vendor-neutral toolkit with stable chat/tools/media APIs and 23 provider adapters; its long-running agent harness is still experimental.
- Verdaccio 7 (self-hosted npm registry/proxy) adds staged publishing (approval before a version goes live), 2FA and stricter ownership checks: useful supply-chain controls for private registries.
- Structs: a usable implementation of the Stage 2 shared-structs proposal so worker threads can share objects instead of serialising copies.
- Chrome 156 stops caching failed module fetches, so a failed dynamic `import()` can be retried. Knip helped Sentry delete 28,000 unused lines; Bun 1.4.4 adds a Prettier-compatible `bun fmt`.

## Links

### Lead stories

- [TanStack AI 1.0: The Vendor-Neutral AI Toolkit Goes Stable](https://tanstack.com/blog/tanstack-ai-1-0) — TanStack's framework-agnostic AI toolkit reaches 1.0 with stable core APIs for its client-server chat architecture, 23 provider adapters, 8 UI frameworks, rewritten docs and a backward-compatible upgrade from the alpha.
- [TanStack AI agent harness](https://tanstack.com/blog/tanstack-ai-1-0#one-more-thing-the-agent-harness) — The section of the same post on a new, still-experimental harness for long-running agent sessions and coding agents.
- [Announcing TypeScript 7.1 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/) — Daniel Rosenwasser's post on a TypeScript 7 release that is faster and leaner than 7.0, adding import attributes in ambient module declarations, stable ES2026 support, new library methods and a structured preview API for tool builders.
- [TypeScript 7.1 API](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/#typescript-7.1-api) — The section of the beta post describing the new programmatic API, including content mappers for type-checking code embedded in other file types.
- [Source phase imports in TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/#source-phase-imports) — The section on the `source` import keyword, which loads a module's source without evaluating it.
- [GTA.js: 1997's Grand Theft Auto, But in JavaScript](https://www.bram.us/2026/10/22/gta-js/) — Bramus Van Damme describes his side project reimplementing the original top-down GTA engine in JavaScript and WebGL, rebuilt from community documentation; it is playable, though physics and animation differ from the original.
- [GTA.js](https://gtajs.wtf/) — The playable demo, written in TypeScript with Three.js, which parses the original game's data files to render the city, cars, pedestrians and missions, with a minimap and touch controls.
- [The 2D physics prototype behind GTA's vehicles](https://patkerr.co.uk/2d-vehicles/) — Pat Kerr tells the story of the 1996 GFA BASIC vehicle simulation that fed into GTA's car handling and presents a JavaScript remake with car, ship and brick modes and an explanation of its rigid-body model.

### In brief

- [Deno foundation comment](https://github.com/denoland/deno/issues/37030#issuecomment-6310897867) — The Deno issue announcing the move to Cloudflare, which commits to maintenance with no new features until October 2027 and says the team is looking at how to organise development after that; the copy read predates the linked comment about a foundation.
- [Ende](https://ende.sh/) — A new fork of Deno that keeps TypeScript support, the permissions model and web APIs, drops Node.js compatibility and other legacy features, renames the Deno APIs, and gives migration steps.
- [WebKit features for Safari 27.1](https://webkit.org/blog/18486/webkit-features-for-safari-27-1/) — Safari 27.1 ships with the folding iPhone Duo, shows PDFs as two pages when the phone is half folded, and previews the Device Posture and Viewport Segments APIs so pages can adapt to folds.
- [Chrome 156 release notes](https://chromestatus.com/release-notes/156) — Chrome 156 stops caching failed module fetches so `import()` can be retried, and also brings WebTransport custom headers, a CSS `random()` function, IndexedDB on SQLite, a WebRTC diagnostic logging API and the start of FencedFrame's removal.

### Releases

- [Node.js v26.12.1 (Current)](https://nodejs.org/en/blog/release/v26.12.1) — Security release fixing ten CVEs, including the Node2Shell Brotli flaw.
- [Node.js v24.22.1 (LTS)](https://nodejs.org/en/blog/release/v24.22.1) — The same security fixes for the 24.x LTS line.
- [Node.js v22.23.4](https://nodejs.org/en/blog/release/v22.23.4) — The same security fixes for the 22.x line.
- [Node2Shell (CVE-2026-111497) RCE analysis](https://ellio.tech/en/blog/node2shell-cve-2026-111497-rce-on-stock-nodejs-builds/) — ELLIO's analysis of a bug in Google's Brotli decoder that gives an attacker a shell on a stock Node.js build through a malformed compressed body; it lists affected versions and patches and reports that scanning for vulnerable hosts has begun.
- [Bun v1.4.4](https://bun.com/blog/bun-v1.4.4) — Adds `bun fmt`, a Prettier-compatible formatter reported as 3x to 6x faster than oxfmt, plus a faster `bun check`, Yarn Berry lockfile migration and retries in `bun install`, lower CPU use in `Bun.SQL`, and 271 fixed issues.
- [Electron 45](https://www.electronjs.org/blog/electron-45-0) — Moves to Chromium 156, V8 15.6 and Node 24.22, with faster startup, new screen-capture permission requests, an experimental local AI handler for the Prompt API and macOS platform passkeys; 42.x is no longer supported.
- [pnpm 12.16](https://pnpm.io/blog/releases/12.16.0) — A minor release of the package manager.
- [Remix 3.1](https://github.com/remix-run/remix/releases/tag/remix%403.1.0) — The first minor release of Remix 3.
- [axios 1.21](https://github.com/axios/axios/releases/tag/v1.21.0) — A minor release of the HTTP client.
- [Deno 2.9.8](https://github.com/denoland/deno/releases/tag/v2.9.8) — A patch release of the Deno runtime.

### Articles and videos

- [Parser Combinators in TypeScript, Built From Scratch](https://t3.at/blog/parser-combinators/) — Florian Schindler builds parser combinators step by step, from small parsers that return a value plus the remaining input to helpers like `pSeq`, `pMap` and `pRepeat`, ending with a parser that turns `ping` output into typed data.
- [Dead Code Shouldn't Exist: How Sentry Cut 28,000 Lines](https://tkdodo.eu/blog/dead-code-shouldnt-exist) — Dominik Dorfmeister's talk as slides and transcript: unused code adds cognitive load, slows upgrades and can bloat bundles, and Knip found 28,000 removable lines at Sentry using entry points and project structure.
- [Knip](https://knip.dev/) — The project linter that finds unused files, exports and dependencies in JavaScript and TypeScript repos, with over 200 framework and tool plugins and monorepo support.
- [Building an Isolated Preview for AI-Generated HTML](https://blog.master.dev/building-an-isolated-preview-for-ai-generated-html/) — Keshav Malik shows three attacks that let model-written HTML in a `srcdoc` iframe read the host page, escape the frame and send data out, then closes them with an empty `sandbox`, a strict CSP and validated `postMessage` traffic.
- [A First Look at TypeScript 7.1's Content Mappers](https://jovidecroock.com/blog/typescript-7-content-mappers/) — Jovi De Croock explains that TypeScript 7 no longer loads tsserver plugins and shows how content mappers can stand in for them by generating types from CSS modules and `.graphql` files.
- [How Engines Turn Dynamic Objects Into Fast Field Access](https://bernsteinbear.com/blog/object-shapes/) — Max Bernstein explains why hash tables are slow for object attributes and how shapes (maps) and inline caches speed up lookups, with a C++ runtime sketch.
- [Software is Slow Because of Bad Design, Not Slow Languages](https://seangoedecke.com/software-is-slow-because-of-bad-design-not-slow-languages/) — Sean Goedecke argues that most programs are I/O-bound and already call fast libraries, so AI rewrites into faster languages help less than profiling and redesigning.

### Code and tools

- [Structs: TC39's Shared Structs Proposal, But Usable Today](https://structs.arv.tools/) — Erik Arvidsson's compiler and runtime for the structs proposal, providing structs, shared structs, `SharedArray`, `Atomics.Mutex` and `Atomics.Condition` so workers can share objects instead of copying them.
- [TC39 structs proposal](https://github.com/tc39/proposal-structs) — The Stage 2 proposal for fixed-layout structs, shared structs that several threads can use at once, and `Atomics.Mutex` and `Atomics.Condition` for synchronising them.
- [Structs playground](https://structs.arv.tools/playground/) — An in-browser editor that compiles struct and shared struct syntax to JavaScript and runs it on Web Workers that share memory.
- [Introducing TanStack Redact: A Slimmer React Runtime](https://tanstack.com/blog/introducing-tanstack-redact) — Tanner Linsley introduces a browser-only replacement for React and React DOM that a build plugin swaps in for Vite, Start, Vinext and Next.js apps, keeping React on the server and cutting client JavaScript by up to about 70%, though rendering is synchronous only.
- [Verdaccio 7.0](https://github.com/verdaccio/verdaccio/releases/tag/v7.0.0) — The self-hosted npm registry and proxy adds experimental staged publishing, where new versions wait for approval, two-factor authentication and stricter ownership checks.
- [Biome 2.6](https://biomejs.dev/blog/biome-v2-6/) — Biome adds Markdown, SCSS and YAML support, JavaScript plugins for custom lint rules as a developer preview, better Tailwind integration, a `biome inspect` command, Stylelint migration and a rewritten, faster core.
- [CoffeeScript 2.7.1](https://github.com/jashkenas/coffeescript/releases/tag/2.7.1) — The first CoffeeScript release in four and a half years, fixing Node 22+ issues and supporting JSON import attributes.
- [CoffeeScript](https://coffeescript.org/) — The project home for the language that compiles to JavaScript, with docs on its syntax, async functions, JSX support and command-line options.
- [My JSConf.US Presentation](https://brendaneich.com/2011/05/my-jsconf-us-presentation/) — Brendan Eich's 2011 post on the Harmony proposals for ES6, asking developers to give TC39 feedback and discussing shorter function syntax, classes and binary data.
- [oxlint 1.89](https://github.com/oxc-project/oxc/releases/tag/oxlint_v1.89.0) — The Rust linter now treats the upstream recommended rules of its React, Vue, Next.js, Jest, Vitest and other plugins as recommended, so upgrades may surface more warnings.
- [Mutative 2.0](https://mutative.js.org/blog/releases/2.0/) — Keeps the 1.x API while speeding up updates with native array method handling, fixing patch and Set draft edge cases, tightening types and making production builds predictable.
- [SonicJS 3.0](https://github.com/SonicJs-Org/sonicjs/releases/tag/v3.0.0) — Version 3 of the Hono-based headless CMS for Cloudflare Workers rebuilds the data layer, auth and plugin system.
- [SonicJS](https://sonicjs.com/) — Project site for the MIT-licensed, TypeScript-first headless CMS with near-zero cold starts, auto-generated REST APIs, a built-in MCP server and deployment to Workers, Docker or your own servers.
- [query-string](https://github.com/sindresorhus/query-string) — Parses and stringifies URL query strings.
- [query-string 10.0.0](https://github.com/sindresorhus/query-string/releases/tag/v10.0.0) — Now throws when given values it cannot represent.
- [ShareDB](https://github.com/share/sharedb) — A realtime database backend built on operational transformation; version 7.0 is out.

### Elsewhere in the ecosystem

- [eMudhra, Brotli, and the Long Tail of a Security Fix](https://socket.dev/blog/emudhra-brotli-security-fix) — Socket explains that the Brotli memory-corruption fix, like the eMudhra certificate fix, has to reach every bundled copy of the library, so teams must track and rebuild dependencies rather than rely on one upstream patch.
- [Another year, another $1,000,000 to open source maintainers](https://blog.sentry.io/another-year-another-1-000-000-to-open-source-maintainers/) — Sentry raised its open-source giving from $750,000 to $1 million, split between thanks.dev payouts to maintainers and direct grants to foundations, as part of its Open Source Pledge.
- [CSS-Tricks has a new owner!](https://css-tricks.com/css-tricks-has-a-new-owner/) — Geoff Graham takes CSS-Tricks over from DigitalOcean and plans to rebuild it as a community learning site, bring back the newsletter and publish less often.
- [A farewell to Arc](https://arc.net/) — The Browser Company will shut Arc down on December 22, 2026, stopped new sign-ups on October 22, and points users to Dia with data import; accounts and data are deleted within 30 days of shutdown.
- [Dia](https://www.diabrowser.com/) — The Browser Company's AI-focused work browser for macOS and Windows, with daily briefs, answers drawn from your tabs and tools, separate profiles and grouped tabs.
- [Markdown files in Google Docs and Drive](https://developers.googleblog.com/preview-edit-and-collaborate-on-markdown-md-files-natively-in-google-docs-and-drive/) — Google Docs can now open, edit and co-edit `.md` files without conversion, keeping tables and lists intact, and Drive shows rendered previews.

## Packages and tools

- [@tanstack/ai](https://www.npmjs.com/package/@tanstack/ai) — Vendor-neutral, framework-agnostic AI toolkit; 1.0 stabilises chat, tools and media APIs with 23 provider adapters and adds an experimental agent harness. · area: ai-llm
- [typescript](https://www.npmjs.com/package/typescript) — The TypeScript compiler; 7.1 beta adds a programmatic API, content mappers, source phase imports and `--target es2026`. · area: build-tooling
- [GTA.js](https://gtajs.wtf/) — Browser reimplementation of the 1997 GTA engine in TypeScript and Three.js that loads the original data files. · area: frontend-ui
- [Deno](https://deno.com/) — TypeScript-first runtime; the team is working on moving it into a foundation, and 2.9.8 is out. · area: runtime
- [Ende](https://ende.sh/) — Fork of Deno that drops Node compatibility and focuses on sandboxing. · area: runtime
- [Node.js](https://nodejs.org/) — v26.12.1, v24.22.1 and v22.23.4 fix ten CVEs including the Node2Shell Brotli RCE. · area: runtime
- [Bun](https://bun.com/) — All-in-one runtime; 1.4.4 adds `bun fmt`, a fast Prettier-compatible formatter. · area: runtime
- [electron](https://www.npmjs.com/package/electron) — Desktop apps with web tech; 45 moves to Chromium 156, V8 15.6 and Node 24.22 and adds Prompt API hooks. · area: frontend-ui
- [pnpm](https://www.npmjs.com/package/pnpm) — Fast, disk-efficient package manager; 12.16 released. · area: build-tooling
- [remix](https://www.npmjs.com/package/remix) — The Remix web framework; 3.1 released. · area: web-frameworks
- [axios](https://www.npmjs.com/package/axios) — Promise-based HTTP client; 1.21 released. · area: http-networking
- [prettier](https://www.npmjs.com/package/prettier) — Code formatter whose config `bun fmt` reuses. · area: build-tooling
- [oxfmt](https://www.npmjs.com/package/oxfmt) — Oxc's formatter, whose config `bun fmt` also reads. · area: build-tooling
- [knip](https://www.npmjs.com/package/knip) — Finds unused files, exports and dependencies; Sentry used it to remove 28,000 lines. · area: build-tooling
- [@tanstack/redact](https://www.npmjs.com/package/@tanstack/redact) — Smaller browser replacement for React and React DOM swapped in by a build plugin; rendering is synchronous only. · area: frontend-ui
- [Structs](https://structs.arv.tools/) — Usable-today implementation of the TC39 structs and shared structs proposal, with a compiler and playground. · area: utilities
- [verdaccio](https://www.npmjs.com/package/verdaccio) — Self-hosted npm registry and proxy; 7.0 adds staged publishing, 2FA and stricter ownership checks. · area: security
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — Rust formatter and linter; 2.6 adds Markdown, YAML and SCSS and previews JavaScript lint plugins. · area: build-tooling
- [coffeescript](https://www.npmjs.com/package/coffeescript) — Language that compiles to JavaScript; 2.7.1 is the first release in four and a half years. · area: build-tooling
- [oxlint](https://www.npmjs.com/package/oxlint) — Rust-based linter; 1.89 counts plugins' upstream recommended rules as recommended. · area: build-tooling
- [mutative](https://www.npmjs.com/package/mutative) — Immer-style immutable updates; 2.0 is faster and fixes patch edge cases. · area: utilities
- [immer](https://www.npmjs.com/package/immer) — The immutable-update library Mutative benchmarks against. · area: utilities
- [@sonicjs-cms/core](https://www.npmjs.com/package/@sonicjs-cms/core) — SonicJS headless CMS for Cloudflare Workers; 3.0 rebuilds the data layer, auth and plugins. · area: web-frameworks
- [hono](https://www.npmjs.com/package/hono) — Web-standards framework that SonicJS is built on. · area: web-frameworks
- [query-string](https://www.npmjs.com/package/query-string) — Parse and stringify URL query strings; 10.0 throws on unrepresentable values. · area: http-networking
- [sharedb](https://www.npmjs.com/package/sharedb) — Realtime JSON database backend based on operational transformation; 7.0 released. · area: databases-orms
- [Arc](https://arc.net/) — The Browser Company's Chromium browser, being shut down on December 22, 2026. · area: utilities
- [Dia](https://www.diabrowser.com/) — The Browser Company's AI work browser that Arc users are pointed to. · area: ai-llm

## Worth learning next

- Auditing where your Node services decompress untrusted input (zlib/Brotli) and adding size limits.
- Running a private npm proxy with staged publishing as part of supply-chain hardening.

## Source

- Issue on the web: https://javascriptweekly.com/issues/808
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17e8b975238da2)
