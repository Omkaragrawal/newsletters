---
title: "JavaScript Weekly #776: TypeScript 6.0 RC and Solid 2.0 beta arrive"
source: "JavaScript Weekly"
date: 2026-03-10
topic: nodejs
tags: [typescript, node-permissions, supply-chain-security, prompt-injection, weekly-digest]
link: "https://javascriptweekly.com/issues/776"
gmail_thread: "19cd9359a898ec4f"
---

## Summary

Issue #776 leads with Solid 2.0's first beta (native async in the reactive graph, `<Suspense>` replaced by `<Loading>`, a first-class `action()` primitive) and the TypeScript 6.0 release candidate, the stepping stone to the Go-based TypeScript 7.0. It also covers TC39's March meeting (Temporal heading for stage 4), minifier benchmarks, Node.js 25.8.0's `--permission-audit` mode, Astro 6, Patreon's seven-year migration of 11,000 files to TypeScript, a prompt-injection attack that stole npm publish tokens through an AI issue-triage bot, a JavaScript worm on Wikipedia's Meta-Wiki, and JSLinux gaining x86_64 support.

## Key takeaways

- Node.js 25.8.0 adds `--permission-audit`, which runs the permission model in warn-only mode; use it to discover what file, network and child-process access a service really needs before enforcing permissions.
- TypeScript 6.0 is mostly about preparing `tsconfig.json` for the native TypeScript 7.0; doing the 6.0 config changes now makes the 7.0 jump smaller.
- An AI issue-triage workflow that put the issue title straight into its prompt was the first step of a three-stage attack ending in stolen npm publish tokens: treat any untrusted text reaching a CI agent as code, and keep publish secrets out of jobs that run on public triggers.
- A dormant shared global script, triggered by accident, vandalised nearly 4,000 Wikipedia Meta-Wiki pages, a reminder that shared, site-wide scripts are a large blast radius.
- Minifier choice: SWC compresses best overall, while Minify and Oxc's minifier are close behind and much faster.
- Large TypeScript migrations are years-long: Patreon took seven years for about a million lines, so plan tooling and incremental adoption, not a big-bang rewrite.

## Links

### Top stories

- [Solid v2.0.0 Beta](https://github.com/solidjs/solid/releases/tag/v2.0.0-beta.0) — First beta with first-class async (computations can return Promises or async iterables), `<Loading>` instead of `<Suspense>` and an `action()` primitive with optimistic updates. (not read: fetch limit)
- [Solid 2.0 migration guide](https://github.com/solidjs/solid/blob/next/documentation/solid-2.0/MIGRATION.md) — The list of breaking changes for existing Solid apps. (not read: fetch limit)
- [The architectural case for Solid 2.0](https://hackmd.io/@0u1u3zEAQAO0iYWVAStEvw/rJM9ws3Kbg) — An AI-written essay, commissioned by Ryan Carniato, arguing fine-grained reactivity suits an agent-driven world. (not read: fetch limit)
- [Trying to break Solid 2.0 (livestream)](https://www.youtube.com/watch?v=-VzCdz7zfPc) — Ryan Carniato pushes the beta to its limits. (not read: failed)
- [Announcing TypeScript 6.0 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0-rc/) — The release candidate, with only small changes since the beta, positioned as preparation for TypeScript 7.0. (not read: fetch limit)

### In brief

- [TC39 113th meeting agenda](https://github.com/tc39/agendas/blob/main/2026/03.md) — The March 2026 committee agenda. (not read: fetch limit)
- [Temporal to stage 4 (slides)](https://ptomato.name/talks/tc39-2026-03/) — The presentation proposing Temporal for stage 4. (not read: fetch limit)
- [Minification Benchmarks](https://github.com/privatenumber/minification-benchmarks) — Regularly updated comparison of JavaScript minifiers by size and speed. (not read: fetch limit)
- [Eleventy becomes Build Awesome](https://www.11ty.dev/blog/build-awesome/) — The static site generator moves under the Font Awesome umbrella with a new name. (not read: fetch limit)
- [dotJS 2026 CFP](https://www.dotjs.io/speak) — Call for papers for the Paris conference on September 1, open until April 28. (not read: fetch limit)

### Releases

- [Node.js 25.8.0 (Current)](https://nodejs.org/en/blog/release/v25.8.0) — Release that adds the permission audit option. (not read: fetch limit)
- [nodejs/node#61869: --permission-audit](https://github.com/nodejs/node/pull/61869) — The PR adding warning-only mode for the permission model. (not read: fetch limit)
- [Node.js permission model docs](https://nodejs.org/api/permissions.html) — How Node restricts file system, child process, worker and network access. (not read: fetch limit)
- [Astro 6.0](https://astro.build/blog/astro-6/) — `astro dev` uses Vite's Environment API so dev runs your production runtime, plus a new Fonts API. (not read: fetch limit)
- [Knockout 3.5.2](https://github.com/knockout/knockout/releases/tag/v3.5.2) — First update to the MVVM library in six years. (not read: fetch limit)
- [ESLint v10.0.3](https://eslint.org/blog/2026/03/eslint-v10.0.3-released/) and [ESLint v9.39.4](https://eslint.org/blog/2026/03/eslint-v9.39.4-released/) — Patch releases on both lines. (not read: fetch limit)
- [Ember 6.11](https://blog.emberjs.com/ember-released-6-11/), [Ionic Framework 8.8](https://ionic.io/blog/announcing-ionic-framework-8-8), [React Native 0.85 RC.0](https://github.com/facebook/react-native/releases/tag/v0.85.0-rc.0), [pnpm v10.32.0](https://github.com/pnpm/pnpm/releases/tag/v10.32.0), [Recharts 3.8](https://github.com/recharts/recharts/releases/tag/v3.8.0), [Jest 30.3](https://github.com/jestjs/jest/releases/tag/v30.3.0) — Other releases of the week. (not read: fetch limit)

### Articles and videos

- [Seven Years to TypeScript: Migrating 11,000 Files at Patreon](https://www.patreon.com/posts/seven-years-to-typescript-152144830) — Retrospective on the tools and techniques used to convert a million lines of JavaScript after new code was already in TypeScript. (not read: fetch limit)
- [Building a real-time todo app with Jazz and Vue 3](https://alexop.dev/posts/building-real-time-todo-app-jazz-vue/) — Using Jazz, a distributed database with real-time sync and local reactive JSON state. (not read: fetch limit)
- [A tale of stealing npm publish tokens by opening a GitHub issue](https://neciudan.dev/cline-ci-got-compromised-here-is-how) — How an issue title fed into an AI triage prompt started a three-stage CI compromise. (not read: fetch limit)
- [Wikipedia hit by self-propagating JavaScript worm](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/) — A dormant script, accidentally triggered by a Wikimedia employee, abused a shared global script and vandalised nearly 4,000 pages. (not read: fetch limit)
- [How to decode a VIN in JavaScript](https://cardog.app/blog/vin-decoder-javascript) — Parsing Vehicle Identification Numbers. (not read: fetch limit)
- [Building async page transitions in vanilla JavaScript](https://tympanus.net/codrops/2026/02/26/building-async-page-transitions-in-vanilla-javascript/) — Animated page transitions without a framework. (not read: fetch limit)

### Code and tools

- [VMPrint sample PDF](https://github.com/cosmiciron/vmprint/blob/main/documents/readme-assets/readme.pdf) — Example output of the pure-JS typesetting engine. (not read: fetch limit)
- [TinyBase architectural options](https://tinybase.org/guides/the-basics/architectural-options/) — Ways to combine TinyBase with cloud storage, client stores and SQL databases. (not read: fetch limit)
- [TinyBase v8.0 release notes](https://tinybase.org/guides/releases/#v8-0) — Middleware and storing objects and arrays in cells. (not read: fetch limit)
- [ArkType 2.2](https://arktype.io/docs/blog/2.2) — Adds `type.fn` for runtime-validated function inputs and return values. (not read: fetch limit)

### Elsewhere

- [JSLinux](https://bellard.org/jslinux/) — Fabrice Bellard's in-browser Linux VM now supports x86_64, AVX-512 and APX. (not read: fetch limit)
- [How JSLinux works](https://bellard.org/jslinux/tech.html) — Technical notes; the biggest limit is a network proxy capped at 40KB/s. (not read: fetch limit)
- [Hacker News discussion of JSLinux](https://news.ycombinator.com/item?id=47312829) — Use cases people suggested. (not read: fetch limit)
- [You can use newline characters in URLs](https://lemire.me/blog/2026/02/28/you-can-use-newline-characters-in-urls/) — Newlines and tabs inside URLs in HTML are ignored by browsers. (not read: fetch limit)
- [Compiling Node 22 on a Jetson Nano](https://brtkwr.com/posts/2026-03-02-upgrading-openclaw-to-latest-node22-on-jetson-nano/) — It took about 27 hours. (not read: fetch limit)
- [Flappy Bird with CSS and no JavaScript](https://blog.scottlogic.com/2026/03/09/noJS-3-flappy-bird.html) — Recreating the game in pure CSS. (not read: fetch limit)

## Packages and tools

- [solid-js](https://www.npmjs.com/package/solid-js) — Fine-grained reactive UI library; 2.0 beta adds native async and actions. · area: frontend-ui
- [typescript](https://www.npmjs.com/package/typescript) — 6.0 RC, the bridge release before the Go-based 7.0. · area: build-tooling
- [@swc/core](https://www.npmjs.com/package/@swc/core) — Rust-based compiler and minifier; best overall in the minification benchmarks. · area: build-tooling
- [Minify](https://github.com/tdewolff/minify) — Go minifier for JS, CSS and HTML; slightly larger output but much faster. · area: build-tooling
- [Oxc](https://github.com/oxc-project/oxc) — Rust JavaScript toolchain whose minifier is close to SWC and faster. · area: build-tooling
- [astro](https://www.npmjs.com/package/astro) — 6.0 uses Vite's Environment API in dev and adds a Fonts API. · area: web-frameworks
- [knockout](https://www.npmjs.com/package/knockout) — Classic MVVM library; 3.5.2 is its first release in six years. · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — Linter; v10.0.3 and v9.39.4 patches. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; v10.32.0. · area: build-tooling
- [jest](https://www.npmjs.com/package/jest) — Test runner; 30.3. · area: testing
- [recharts](https://www.npmjs.com/package/recharts) — React charting library; 3.8. · area: frontend-ui
- [jazz-tools](https://www.npmjs.com/package/jazz-tools) — Distributed database with real-time sync and local reactive JSON state. · area: databases-orms
- [RevoGrid](https://github.com/revolist/revogrid) — High-performance data grid for very large datasets, usable from Vue, Angular, React, Svelte or plain JS. · area: frontend-ui
- [arktype](https://www.npmjs.com/package/arktype) — TypeScript-first validation where the type is the runtime validator; 2.2 adds runtime-validated functions. · area: data-validation
- [tinybase](https://www.npmjs.com/package/tinybase) — Reactive data store and sync engine for local-first apps; 8.0 adds middleware. · area: databases-orms
- [VMPrint](https://github.com/cosmiciron/vmprint) — Pure-JS typesetting engine with deterministic PDF layout, an alternative to headless Chrome printing. · area: utilities
- [SQLite JS](https://github.com/sqliteai/sqlite-js) — Write custom SQLite functions in JavaScript; 1.3. · area: databases-orms
- [heapify](https://www.npmjs.com/package/heapify) — Fast binary-heap priority queue; 1.0. · area: utilities
- [OpenPlayer.js](https://github.com/openplayerjs/openplayerjs) — Modular, tree-shakeable HTML5 media player; 3.0. · area: frontend-ui
- [emittery](https://www.npmjs.com/package/emittery) — Simple modern async event emitter; 2.0. · area: utilities
- [svelte-sonner](https://www.npmjs.com/package/svelte-sonner) — Toast notifications for Svelte; 1.1. · area: frontend-ui
- [EmbedPDF](https://github.com/embedpdf/embed-pdf-viewer) — Framework-agnostic PDF viewer; 2.8. · area: frontend-ui
- [tabulator-tables](https://www.npmjs.com/package/tabulator-tables) — Interactive data tables; 6.4. · area: frontend-ui
- [melonJS](https://github.com/melonjs/melonJS) — Lightweight HTML5 2D game engine; 18.0. · area: frontend-ui
- [flatted](https://www.npmjs.com/package/flatted) — Fast, minimal circular JSON parser; 3.4. · area: utilities
- [poku](https://www.npmjs.com/package/poku) — Cross-platform test runner; 4.0. · area: testing

## Worth learning next

- Try `node --permission-audit` on one of your services to map its real file and network access, then switch to `--permission`.
- Hardening GitHub Actions that run AI agents on untrusted issue or PR text (no secrets on `issues` triggers, least-privilege tokens).

## Source

- Issue on the web: https://javascriptweekly.com/issues/776
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd9359a898ec4f)
