---
title: "JavaScript Weekly #778: TypeScript 6.0, Next.js 16.2, and a new Node.js runtime"
source: "JavaScript Weekly"
date: 2026-03-25
topic: nodejs
tags: [javascript-weekly, typescript, nodejs-releases, security-releases, dependency-bloat, webassembly]
link: "https://javascriptweekly.com/issues/778"
gmail_thread: "19d215adc4da688a"
---

## Summary

Issue #778 leads with TypeScript 6.0, the bridge release before the Go-based TypeScript 7.0, whose main job is to change defaults and deprecate old options so projects are ready for 7.0. In brief: a petition from Fedor Indutny asks Node.js core to reject AI-assisted contributions, many Deno employees left the company, and every maintained Node.js line got security releases for nine vulnerabilities. The articles explain why `node_modules` grows so large, why a TypeScript rewrite beat a Rust plus WASM parser, a large React SSR benchmark from Platformatic, and why Inngest still uses worker threads. Tools include the pnpm 11 beta with a SQLite-backed store and Edge.js, which runs unmodified Node apps inside a WebAssembly sandbox.

## Key takeaways

- TypeScript 6.0 flips defaults ahead of 7.0: `strict` is on, `module` is `esnext`, `rootDir` is `.`, and `types` now defaults to `[]`, so packages in `node_modules/@types` are no longer pulled in automatically. Expect missing global types (for example `node`) after upgrading and list them in `types` explicitly.
- TypeScript 6.0 deprecates the `es5` target, AMD/UMD/SystemJS module output and `--baseUrl`; `--stableTypeOrdering` makes 6.0 order types like 7.0 so you can find inference differences before switching compilers.
- Node.js March 2026 security releases patch 9 issues (2 high) across 20.x, 22.x, 24.x and 25.x, including a TLS server crash from a throwing `SNICallback` and a process crash when a `__proto__` header is read through `req.headersDistinct`. Upgrade to 20.20.2, 22.22.2, 24.14.1 or 25.8.2.
- Three sources of dependency bloat: ES3-era compatibility packages, micro-libraries with a single consumer, and ponyfills for APIs every runtime has shipped for years. Auditing for these (the e18e project tracks replacements) is a cheap way to shrink installs.
- Crossing the WASM-JS boundary is not free: for a parser that returns many small objects, a pure TypeScript version was 2 to 4 times faster than the Rust plus WASM one.
- Next.js 16.2 got roughly 50% faster server rendering by replacing a `JSON.parse` reviver (which crosses V8's C++/JS boundary for every key) with plain `JSON.parse` plus a JavaScript walk, a trick worth remembering for any hot JSON path in Node.

## Links

### Featured

- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — Release post: Temporal typing improvements, `RegExp.escape`, new defaults, deprecations and `--stableTypeOrdering` to prepare for the native 7.0 compiler; summary from the issue. (not read: fetch limit)
- [TypeScript's self-hosted compiler source](https://github.com/microsoft/TypeScript/tree/main/src/compiler) — The JavaScript-implemented compiler that 6.0 is the last major release of. (not read: fetch limit)
- [A 10x faster TypeScript (native port)](https://devblogs.microsoft.com/typescript/typescript-native-port/) — The earlier announcement of the Go port that becomes TypeScript 7.0; summary from the issue. (not read: fetch limit)
- [TypeScript 6.0: simple default changes](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#simple-default-changes) — The section listing the new defaults for `strict`, `module`, `rootDir` and `types`. (not read: fetch limit)
- [Deprecated: AMD, UMD and SystemJS module values](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#deprecated:-amd-umd-and-systemjs-values-of-module) — Why the legacy module outputs are going away. (not read: fetch limit)
- [Deprecated: --baseUrl](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#deprecated:---baseurl) — The section on removing `baseUrl` and moving to `paths`. (not read: fetch limit)

### In brief

- [No slop in Node.js core](https://github.com/indutny/no-slop-in-nodejs-core) — A petition started by the io.js fork's creator asking Node.js core to decline contributions written with AI assistance; summary from the issue. (not read: fetch limit)
- [Deno employee departures (Bluesky post)](https://bsky.app/profile/marvinh.dev/post/3mhbtbl2ptk23) — One of several posts from Deno staff announcing they were leaving the company. (not read: failed)
- ["Deno is not going away" (Bluesky post)](https://bsky.app/profile/collinsworth.dev/post/3mhdpgmoao22j) — A Deno employee, speaking personally, says the company continues despite hard times. (not read: failed)
- [Chibivue](https://book.chibivue.land/) — An online book and code project that walks through building a minimal Vue.js from scratch. (not read: fetch limit)

### Releases

- [Next.js 16.2](https://nextjs.org/blog/next-16-2) — About 87% faster `next dev` startup, 25-60% faster HTML rendering from a React change that drops the `JSON.parse` reviver, Server Function logging in dev, a hydration diff indicator, `next start --inspect`, stable Adapters and experimental `unstable_catchError()`.
- [Storybook 10.3.0](https://github.com/storybookjs/storybook/releases/tag/v10.3.0) — Adds Vite 8, Next.js 16.2 and ESLint 10 support and previews an MCP server for React development. (not read: fetch limit)
- [Node.js March 2026 security releases](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) — Fixes for 9 issues (2 high, 5 medium, 2 low) in 20.x, 22.x, 24.x and 25.x; the high ones are a TLS `SNICallback` crash (incomplete earlier fix) and a `__proto__` header crash via `req.headersDistinct`.
- [Deno 2.7.6](https://github.com/denoland/deno/releases/tag/v2.7.6) — `deno eval` detects CommonJS vs ESM automatically and `--cpu-prof-flamegraph` writes interactive SVG flame graphs. (not read: fetch limit)
- [Bun 1.3.11](https://bun.com/blog/bun-v1.3.11) — Point release of the Bun runtime. (not read: fetch limit)
- [Valibot 1.3](https://valibot.dev/blog/valibot-v1.3-release-notes/) — Release notes for the modular schema validation library. (not read: fetch limit)
- [ESLint 10.1](https://eslint.org/blog/2026/03/eslint-v10.1.0-released/) — Minor ESLint release. (not read: fetch limit)

### Articles and videos

- [The three pillars of JavaScript bloat](https://43081j.com/2026/03/three-pillars-of-javascript-bloat) — James Garbutt blames huge `node_modules` on ES3-era compat packages, single-consumer micro-libraries and ponyfills for long-shipped APIs, and suggests ways to clean them up; summary from the issue. (not read: fetch limit)
- [Ponyfill](http://ponyfill.com/) — Explains ponyfills: polyfill-like modules that don't patch globals. (not read: fetch limit)
- [e18e](https://e18e.dev/) — The ecosystem performance initiative that tracks lighter replacements for bloated dependencies. (not read: fetch limit)
- [How rewriting a Rust and WASM parser in TypeScript made it faster](https://www.openui.com/blog/rust-wasm-parser) — The Thesys team found the WASM-JS boundary cost dominated, so staying in JavaScript was 2-4x faster for their workload; summary from the issue. (not read: fetch limit)
- [A React SSR framework performance showdown](https://blog.platformatic.dev/react-ssr-framework-benchmark-tanstack-start-react-router-nextjs) — Matteo Collina benchmarks TanStack Start, React Router and Next.js under heavy load; findings led to patches in TanStack and React; summary from the issue. (not read: fetch limit)
- [Two React design choices developers don't like, but can't avoid](https://dev.to/playfulprogramming/two-react-design-choices-developers-dont-like-but-cant-avoid-d6g) — Ryan Carniato on deferred state commits and effect dependency arrays, arguing signal frameworks avoid them only by staying synchronous; summary from the issue. (not read: fetch limit)
- [JavaScript thinks everything's a date](https://futuresearch.ai/blog/javascript-thinks-everythings-a-date/) — How loosely `Date` parses arbitrary strings, and why Temporal is welcome; summary from the issue. (not read: fetch limit)
- [A complete guide to bookmarklets](https://css-tricks.com/a-complete-guide-to-bookmarklets/) — Intro to small JavaScript programs stored in and run from bookmarks. (not read: fetch limit)
- [How to burn $30M on a JavaScript framework](https://www.youtube.com/watch?v=ReAnFFqvCeA) — Fireship's five-minute retrospective of the famo.us project from 2012. (not read: failed)
- [Node.js worker threads are problematic, but they work great for us](https://www.inngest.com/blog/node-worker-threads) — Inngest on where worker threads help them despite their known drawbacks; summary from the issue. (not read: fetch limit)

### Elsewhere in the ecosystem

- [How VS Code builds with AI](https://code.visualstudio.com/blogs/2026/03/13/how-VS-Code-Builds-with-AI) — The VS Code team describes using AI for planning, issue handling and releases, which is why VS Code now ships weekly; summary from the issue. (not read: fetch limit)
- [Rob Pike's 5 rules of programming](https://www.cs.unc.edu/~stotts/COMP590-059-f24/robsrules.html) — The 1989 rules (measure before optimising, simple algorithms and data structures win) that went viral again. (not read: fetch limit)
- [Comprehension debt](https://addyosmani.com/blog/comprehension-debt/) — Addy Osmani argues that with agent-written code the problem shifts from producing code to understanding what you ship; summary from the issue. (not read: fetch limit)
- [Turning off macOS Tahoe menu icons (Mastodon post)](https://mastodon.social/@stroughtonsmith/116262411548746327) — A `defaults write -g NSMenuEnableActionImages -bool NO` tip to hide the new menu icons. (not read: fetch limit)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — 6.0 changes defaults (`strict`, `module: esnext`, `types: []`) and deprecates es5/AMD/UMD/SystemJS/`baseUrl` ahead of the Go-based 7.0 · area: build-tooling
- [next](https://www.npmjs.com/package/next) — Next.js 16.2: faster dev startup and rendering, stable Adapters, `next start --inspect` · area: web-frameworks
- [storybook](https://www.npmjs.com/package/storybook) — 10.3.0 adds Vite 8, Next.js 16.2 and ESLint 10 support and an MCP server preview · area: frontend-ui
- [Deno](https://github.com/denoland/deno) — 2.7.6: CJS/ESM auto-detection in `deno eval`, `--cpu-prof-flamegraph` · area: runtime
- [Bun](https://github.com/oven-sh/bun) — 1.3.11 point release · area: runtime
- [valibot](https://www.npmjs.com/package/valibot) — Modular schema validation library, v1.3 · area: data-validation
- [eslint](https://www.npmjs.com/package/eslint) — Linter, v10.1 · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — 11 beta 0: SQLite-backed store, config overhaul, stricter build-script security by default, new `pnpm sbom` command · area: build-tooling
- [Edge.js](https://edgejs.org/) — Alpha runtime from Wasmer that runs unmodified Node apps with syscalls sandboxed through WebAssembly; pluggable V8, JavaScriptCore or QuickJS engine · area: runtime
- [ArrowJS](https://www.arrow-js.com/) — 1.0 of a reactive UI runtime built on ES modules, template literals and the DOM, with optional WASM-sandboxed component logic · area: frontend-ui
- [sugar-high](https://github.com/huozhi/sugar-high) — 1.0 of a small JSX syntax highlighter that doesn't need React and is themed with CSS · area: frontend-ui
- [htmlparser2](https://github.com/fb55/htmlparser2) — 12.0 of the fast, forgiving HTML/XML parser for server and browser · area: utilities
- [vue-audio-visual](https://github.com/staskobzar/vue-audio-visual) — 3.1, Vue 3 audio visualisation components using the Web Audio API · area: frontend-ui
- [svelte-seo](https://github.com/artiebits/svelte-seo) — 2.1, meta tags, Open Graph and JSON-LD for Svelte apps · area: frontend-ui
- [pnpm/action-setup](https://github.com/pnpm/action-setup) — 5.0 of the GitHub Action that installs pnpm, now on Node.js 24 · area: devops-infra
- [vue-tel-input](https://github.com/iamstevendao/vue-tel-input) — 9.8.0, international phone number input for Vue · area: frontend-ui
- [mediabunny](https://github.com/Vanilagy/mediabunny) — 1.40.0 of the toolkit for reading, writing and converting media files in JS · area: utilities
- [EventCalendar](https://github.com/vkurko/calendar) — 5.5, full-size drag-and-drop event calendar · area: frontend-ui
- [maz-ui](https://github.com/LouisMazel/maz-ui) — 4.9, lightweight UI components for Vue 3 and Nuxt · area: frontend-ui
- [react-joyride](https://github.com/gilbarbara/react-joyride) — 3.0, guided product tours for React apps · area: frontend-ui
- [secretlint](https://github.com/secretlint/secretlint) — Linter that catches secrets committed to repositories · area: security

## Worth learning next

- Plan a TypeScript 6.0 upgrade for a Node service: set `types` explicitly, remove `baseUrl`, and try `--stableTypeOrdering` before testing the TypeScript 7 native compiler.
- Audit a backend's dependency tree for compat packages and ponyfills (e18e's replacement list, `npm ls`), and measure install size before and after.
- When a hot path crosses a boundary (WASM, native addons, `JSON.parse` revivers, worker message passing), benchmark the boundary cost before assuming the "faster" language wins.

## Source

- Issue on the web: https://javascriptweekly.com/issues/778
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d215adc4da688a)
