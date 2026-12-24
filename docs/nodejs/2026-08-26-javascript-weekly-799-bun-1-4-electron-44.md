---
title: "JavaScript Weekly #799: Bun 1.4 is (finally) fresh out of the oven"
source: "JavaScript Weekly"
date: 2026-08-26
topic: nodejs
tags: [bun, javascript, esm, commonjs, nodejs-releases, typescript]
link: "https://javascriptweekly.com/issues/799"
gmail_thread: "1a03a3d6ac31db94"
---

## Summary

Issue #799 leads with Bun 1.4, the first release of Bun's AI-assisted rewrite from Zig to Rust, which focuses on Node.js compatibility and lower CPU and memory use. Also covered: Solid 2.0 RC (async moves into the reactive graph), a recap of Node.js Interactive 2026 (Node moves to one major release a year from 27.x), Electron 44, and release candidates for Waku 1.0, SvelteKit 3 and TanStack AI. Articles include Alex Russell on removing code rather than rescheduling it, Gabor Koos on what `import` and `require` really do, and Cloudflare moving its blog to its own Astro-based CMS; tools include termdom (terminal UIs with a real DOM), Formisch 1.0 and Stryker 10 for mutation testing.

## Key takeaways

- Bun 1.4 adds 1,517 tests from Node's own suite, with node:http, node:fs and other modules passing about 97% of them; idle CPU drops up to 5x, HTTP server peak memory 13 to 48%, and Linux startup is about 2x faster (5.1 ms vs 10.9 ms).
- Bun 1.4 breaking changes to check before upgrading: Node.js 26 module version, `res.writeHeader()` removed, stricter TLS defaults, and YAML now parses `yes`/`no` as strings.
- Node.js moves from two majors a year to one, starting with 27.x: Alpha in October 2026, 27.0.0 Current in April 2027, LTS in October 2027; `node:quic` for HTTP/3 remains behind `--experimental-quic`.
- ESM imports are live bindings resolved before the module body runs, so importers see later reassignments; a destructured `require()` copies the value at call time, which changes behaviour in circular dependencies and dual-published packages.
- Performance work should first delete code that ships, not just reorder when it loads; Alex Russell frames this as a management problem.
- Git 2.54+ has `git history split <ref>` to split a commit hunk by hunk.

## Links

### Featured

- [Bun 1.4 release post](https://bun.com/blog/bun-v1.4) — Long release post: Node test-suite coverage around 97% for key modules, large idle-CPU and memory reductions, faster startup, new built-ins (Bun.Image, Bun.WebView, Bun.markdown, Bun.cron, Bun.Terminal, parallel run and test) and a list of breaking changes.
- [Bun in Rust](https://bun.com/blog/bun-in-rust) — Bun's account of its AI-powered rewrite from Zig to Rust. (not read: fetch limit)
- [Bun 1.4 release video](https://www.youtube.com/watch?v=i38DgEuaJwM) — Video walkthrough of the release. (not read: failed)
- [Music theory for JavaScript developers](https://runjs.app/blog/music-theory-for-programmers) — Derives notes, scales, chords and progressions from arithmetic with runnable Web Audio examples. (not read: fetch limit)
- [Solid 2.0 RC: the big reveal](https://www.solidjs.com/blog/solid-2-0-rc-the-big-reveal) — Async data now flows through ordinary memos; createResource, batch and startTransition are removed; SolidStart becomes a `start: true` Vite plugin flag; the API is frozen. (not read: fetch limit)

### In brief

- [Building app-like experiences with Next.js 16.3](https://nextjs.org/blog/building-app-like-experiences-with-nextjs-16-3) — Aurora Scharff on Next.js 16.3 features for app-like navigation. (not read: fetch limit)
- [Node.js Interactive 2026 recap](https://nodejs.org/en/blog/events/nodejs-interactive-2026) — The Atlanta conference (12-13 August) focused on maintainer sustainability, supply-chain security treated as account security, WinterTC interoperability, the move to one major per year, `node:quic` progress and a beta of doc-kit API docs.
- [TanStack AI RC](https://tanstack.com/blog/tanstack-ai-rc) — TanStack AI enters release candidate with an overview of its features. (not read: fetch limit)
- [React Compiler linting in Oxlint](https://blog.master.dev/react-compiler-linting-just-got-a-rust-native-speedup-in-oxlint/) — Oxlint gains React Compiler rule support in native Rust. (not read: fetch limit)

### Releases

- [Electron 44](https://github.com/electron/electron/releases/tag/v44.0.0) — Drops 32-bit, requires macOS 13+, aligns clipboard with the W3C Clipboard API, adds `net.WebSocket` and window opacity on Linux. (not read: fetch limit)
- [Waku 1.0 RC](https://waku.gg/blog/waku-v1-rc) — Minimal RSC-first React framework, API-frozen, with compile-time-checked navigation and experimental instant paints from cached route shells. (not read: fetch limit)
- [SvelteKit 3 release candidate](https://svelte.dev/blog/sveltekit-3-release-candidate) — Release candidate of the next SvelteKit major. (not read: fetch limit)
- [React Native 0.87](https://reactnative.dev/blog/2026/08/11/react-native-0.87) — Latest React Native release. (not read: fetch limit)
- [ESLint 10.9](https://eslint.org/blog/2026/08/eslint-v10.9.0-released/) and [10.9.1](https://eslint.org/blog/2026/08/eslint-v10.9.1-released/) — Minor and patch releases. (not read: fetch limit)
- [Axios 1.20.0](https://github.com/axios/axios/releases/tag/v1.20.0) — New Axios release. (not read: fetch limit)
- [pnpm 11.23](https://pnpm.io/blog/releases/11.23) — New pnpm release. (not read: fetch limit)

### Articles and videos

- [Notes on performance remediation strategies](https://infrequently.org/2026/08/notes-on-performance-remediation-strategies/) — Alex Russell argues the big performance win is not sending code at all rather than rescheduling it, and that this is mostly a management problem. (not read: fetch limit)
- [Your modules are lying to you: ESM and CommonJS](https://blog.gaborkoos.com/posts/2026-08-14-Your-Modules-Are-Lying-to-You/) — ESM imports are resolved before evaluation and bind live to the exporter's variables; `require()` runs when reached and returns `module.exports`, so destructuring snapshots values while keeping the object sees later changes.
- [The Cloudflare blog now uses EmDash](https://blog.cloudflare.com/cloudflare-blog-uses-emdash/) — How Cloudflare moved its main blog to EmDash, its Astro-based CMS, with k6 load tests and a proxy Worker to ramp traffic during switchover. (not read: fetch limit)
- [EmDash](https://www.emdashcms.com/) — Cloudflare's WordPress-alternative CMS built on Astro. (not read: fetch limit)
- [Anders Hejlsberg on 10x faster TypeScript](https://www.youtube.com/watch?v=cywK3XYYJ2o) — Hour-long interview with TypeScript's creator on the native compiler and why AI won't replace software engineers. (not read: failed)
- [Hiding internal state in TypeScript objects](https://www.carlos-menezes.com/posts/hiding-properties-typescript) — A non-exported unique symbol as a property key keeps internal state out of `Object.keys` and `JSON.stringify`. (not read: fetch limit)
- [Reliable query prefetching with TanStack Router](https://tkdodo.eu/blog/reliable-query-prefetching-with-tanstack-router) — Dominik Dorfmeister on prefetching queries in route loaders. (not read: fetch limit)
- [I patched the TypeScript compiler to add up nine numbers](https://bhugo.dev/blog/compile-time-crimes/1/) — A playful dive into TypeScript compiler internals. (not read: fetch limit)

### Code and tools

- [Microlighter](https://daverupert.com/2026/08/microlighter/) — 2 KB dependency-free syntax highlighter using the CSS Custom Highlight API instead of DOM changes; [live demos](https://davatron5000.github.io/microlighter/). (not read: fetch limit)
- [CSS Custom Highlight API (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Custom_Highlight_API) — Reference for styling text ranges without wrapping them in elements. (not read: fetch limit)
- [termdom](https://termdom.org/) — Real DOM and layout engine that paints to the terminal so TUIs can be written in HTML, CSS and any framework; [v0.1.5](https://github.com/bikeshaving/termdom/releases/tag/v0.1.5) adds CSS grid. (not read: fetch limit)
- [Formisch 1.0](https://formisch.dev/blog/formisch-v1/) — Headless form library driven by a Valibot schema across eight frameworks; v1 adds Angular and React Native and migration guides. (not read: fetch limit)
- [Stryker Mutator](https://stryker-mutator.io/) — Mutation testing 10.0; see [supported mutators](https://stryker-mutator.io/docs/mutation-testing-elements/supported-mutators/) and [getting started](https://stryker-mutator.io/docs/stryker-js/getting-started/). (not read: fetch limit)
- [Ionic Framework 9](https://ionic.io/blog/announcing-ionic-framework-9) — Returns after two years with React Router 6 support and zoneless Angular 21+; [upgrade guide](https://ionicframework.com/docs/updating/9-0). (not read: fetch limit)
- [GTKX 1.3](https://gtkx.dev/blog/gtkx-1-3) — Native GTK Linux desktop apps with React. (not read: fetch limit)

### Elsewhere

- [Next.js team AMA on Reddit](https://www.reddit.com/r/nextjs/comments/1vrq0tp/were_the_nextjs_team_ask_us_anything/) — Thread of answers from the Next.js team. (not read: failed)
- [Intent to ship JPEG XL in Firefox](https://hacks.mozilla.org/2026/08/intent-to-ship-jpeg-xl/) — Jake Archibald on Firefox's coming JPEG XL support, with Chrome planning the same. (not read: fetch limit)
- [CSS-in-JS Arena](https://github.com/gajus/css-in-js-arena) — Compares StyleX, Panda CSS and Bamboo CSS on the same React Router 8 app. (not read: fetch limit)
- [git history split](https://blog.gnoack.org/post/git-history-split) — Splitting a commit is a single command in Git 2.54+ ([Git 2.54 highlights](https://github.blog/open-source/git/highlights-from-git-2-54/#h-rewrite-history-with-git-history)). (not read: fetch limit)
- [n64js](https://github.com/hulkholden/n64js) — An N64 emulator in JavaScript. (not read: fetch limit)

## Packages and tools

- [bun](https://www.npmjs.com/package/bun) — JS runtime; 1.4 is the Rust rewrite with ~97% Node test pass rates on key modules and big CPU/memory cuts. · area: runtime
- [solid-js](https://www.npmjs.com/package/solid-js) — Reactive UI library; 2.0 RC moves async into the reactive graph. · area: frontend-ui
- [next](https://www.npmjs.com/package/next) — React framework; 16.3 adds app-like experience features. · area: web-frameworks
- [@tanstack/ai](https://tanstack.com/blog/tanstack-ai-rc) — TanStack's AI toolkit, now in RC. · area: ai-llm
- [oxlint](https://www.npmjs.com/package/oxlint) — Rust linter; adds React Compiler linting. · area: build-tooling
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; v44 drops 32-bit and adds net.WebSocket. · area: frontend-ui
- [waku](https://www.npmjs.com/package/waku) — Minimal RSC React framework; 1.0 RC. · area: web-frameworks
- [@sveltejs/kit](https://www.npmjs.com/package/@sveltejs/kit) — SvelteKit; 3.0 RC. · area: web-frameworks
- [react-native](https://www.npmjs.com/package/react-native) — Mobile framework; 0.87. · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 10.9 and 10.9.1. · area: build-tooling
- [axios](https://www.npmjs.com/package/axios) — HTTP client; 1.20.0. · area: http-networking
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 11.23. · area: build-tooling
- [EmDash](https://www.emdashcms.com/) — Astro-based CMS from Cloudflare. · area: web-frameworks
- [k6](https://k6.io) — Load testing tool used for Cloudflare's blog switchover. · area: testing
- [microlighter](https://daverupert.com/2026/08/microlighter/) — 2 KB syntax highlighter on the CSS Custom Highlight API. · area: frontend-ui
- [termdom](https://termdom.org/) — Terminal UIs with a real DOM and CSS; v0.1.5 adds grid. · area: cli-terminal
- [ink](https://www.npmjs.com/package/ink) — React renderer for terminal UIs. · area: cli-terminal
- [@formisch/core](https://formisch.dev/blog/formisch-v1/) — Schema-based headless forms; 1.0. · area: frontend-ui
- [valibot](https://www.npmjs.com/package/valibot) — Modular schema validation library. · area: data-validation
- [@stryker-mutator/core](https://stryker-mutator.io/) — Mutation testing framework; 10.0. · area: testing
- [@ionic/core](https://ionic.io/blog/announcing-ionic-framework-9) — Mobile UI toolkit; v9. · area: frontend-ui
- [papaparse](https://www.npmjs.com/package/papaparse) — CSV/JSON parser; 5.7. · area: utilities
- [maplibre-gl](https://github.com/maplibre/maplibre-gl-js) — GPU vector tile maps; 6.6. · area: frontend-ui
- [plotly.js](https://github.com/plotly/plotly.js) — Interactive charts; 4.0. · area: frontend-ui
- [GTKX](https://gtkx.dev/blog/gtkx-1-3) — Native GTK apps with React; 1.3. · area: frontend-ui
- [youtubei.js](https://github.com/LuanRT/YouTube.js/releases/tag/v18.0.0) — Client for YouTube's internal API; 18.0. · area: utilities
- [@tanstack/react-router](https://www.npmjs.com/package/@tanstack/react-router) — Type-safe router with loaders for query prefetching. · area: frontend-ui
- [Bamboo CSS](https://bamboocss.com/docs/overview/getting-started/) — New CSS-in-JS library compared in the arena. · area: frontend-ui

## Worth learning next

- Test a Node.js service on Bun 1.4 and check the breaking changes (TLS defaults, removed APIs, YAML parsing).
- Plan around Node's new one-major-a-year cadence (27.x LTS in October 2027).
- Module semantics in dual ESM/CJS packages and how circular imports behave in each.

## Source

- Issue on the web: https://javascriptweekly.com/issues/799
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03a3d6ac31db94)
