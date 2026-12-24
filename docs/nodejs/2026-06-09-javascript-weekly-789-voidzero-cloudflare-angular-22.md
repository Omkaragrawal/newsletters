---
title: "JavaScript Weekly #789: VoidZero → Cloudflare, and Angular 22 lands"
source: "JavaScript Weekly"
date: 2026-06-09
topic: nodejs
tags: [javascript-weekly, vite, cloudflare, angular, bun, deno]
link: "https://javascriptweekly.com/issues/789"
gmail_thread: "19ead8bb6bf683b1"
---

## Summary

JavaScript Weekly #789. The lead is VoidZero, Evan You's company behind Vite, Vitest, Rolldown and Oxc, joining Cloudflare, with all projects staying MIT-licensed and Cloudflare starting a $1M Vite ecosystem fund. Angular 22 makes Signal Forms, Angular Aria and async reactivity stable. Articles cover engineering values when agents write most code, a fan's worry that Deno is losing its edge chasing Node compatibility, and RedMonk on Bun as a test case for AI-authored core infrastructure. Releases include TanStack Table v9 beta, Node-RED 5.0, Rolldown 1.1 and pnpm 11.5.

## Key takeaways

- Bun is now mostly AI-authored: bots made over half its commits as early as August 2025 and the share has peaked above 80%, while unique human contributors roughly halved and at least 4 of ~7 pre-acquisition staff left; a signal to watch for any runtime you depend on.
- Vite's stewardship is unchanged after the Cloudflare deal (MIT, vendor-neutral, same team), and the $1M fund pays for plugins, core stipends and faster security audits; the stated reason is that monetising OSS tooling alone is hard.
- Agent-era engineering values per Jest's creator: strong ownership, taste about what to build, strict but fast feedback loops, all context kept in the repo, owning core dependencies, and more technical engineering managers.
- Node-RED 5.0 needs Node.js 22.9+ (24 recommended) and drops 32-bit ARM; pnpm 11.5 adds `hoistingLimits` and treats staged publishes as strong trust evidence.
- TypeScript infers a generic's type variable by collecting covariant and contravariant candidates from arguments, then reducing each list to one type, falling back to the default or `unknown`.
- replacements.fyi (from e18e) finds lighter npm packages, snippets or native APIs to replace a dependency, useful for trimming a backend's dependency tree.

## Links

### Top stories

- [VoidZero is joining Cloudflare](https://voidzero.dev/posts/voidzero-cloudflare) — Evan You explains that monetising open-source tooling was hard; Vite, Vitest, Rolldown, Oxc and Vite+ stay MIT-licensed and led by the same team with Cloudflare's backing.
- [Cloudflare supports Vite](https://vite.dev/blog/cloudflare-supports-vite) — The Vite team's view: Vite stays vendor-neutral, and a $1M fund will support popular plugins, core team stipends and faster security audits and releases.
- [Announcing Angular v22](https://blog.angular.dev/announcing-angular-v22-c52bb83a4664) — Signal Forms, Angular Aria and the `resource`/`httpResource` APIs become stable; also dev-server MCP tools, Agent Skills, experimental WebMCP, Navigation API routing, a `@Service` decorator and `injectAsync`.
  - [Signal Forms](https://angular.dev/essentials/signal-forms) — Docs for the signal-based forms API. (not read: fetch limit)
  - [Angular Aria](https://angular.dev/guide/aria/overview) — Docs for Angular's accessible headless components. (not read: fetch limit)
  - [Async reactivity with resource](https://angular.dev/guide/signals/resource) — Docs for signal-based async data loading. (not read: fetch limit)
  - [Navigation API (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Navigation_API) — The browser API the router can now use experimentally. (not read: fetch limit)

### In brief

- [Safari 27 beta: JavaScript](https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/#javascript) — A spec-faithful C++ rewrite of the ES module loader fixes top-level await bugs and module evaluation order.
- [Safari 27 beta: WebAssembly JSPI](https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/#webassembly) — JavaScript Promise Integration lets Wasm pause on a call and resume when a promise settles, easing ports of code that expects synchronous I/O.
- [Electron 43 beta](https://github.com/electron/electron/releases/tag/v43.0.0-beta.1) — Faster startup from an embedded Node.js snapshot, bundles cached as V8 bytecode and link-time optimisation of the main binary. (not read: fetch limit)
- [Rust port of React Compiler (PR #36173)](https://github.com/facebook/react/pull/36173#issuecomment-4608356402) — Experimental Rust port with Babel, OXC and SWC integrations; merged on June 9 after 435 commits with all fixtures passing.

### Releases

- [TanStack Table v9 beta](https://tanstack.com/blog/tanstack-table-v9-taking-form) — State moves to TanStack Store atoms with selector subscriptions for finer re-renders, opt-in tree-shakeable features, a plugin system, `createTableHook` and devtools.
- [Node-RED 5.0](https://nodered.org/blog/2026/06/09/version-5-0-released) — Requires Node.js 22.9+ (24 recommended), drops 32-bit ARM builds, bundles npm, stores new credential files beside the flows file and removes default admin CORS rules.
- [Rolldown 1.1](https://github.com/rolldown/rolldown/releases/tag/v1.1.0) — Minor release of the Rust bundler behind Vite. (not read: fetch limit)
- [pnpm 11.5](https://pnpm.io/blog/releases/11.5) — Adds `hoistingLimits` for hoisted installs, a new prompt library, staged publishes as top-tier trust evidence, and install and `dist-tag` fixes.
- [RunJS 4](https://runjs.app/) — Desktop JavaScript/TypeScript scratchpad app. (not read: fetch limit)
- [Emscripten 6.0](https://github.com/emscripten-core/emscripten/releases/tag/6.0.0) — Major release of the C/C++ to WebAssembly toolchain. (not read: fetch limit)

### Articles and videos

- [Modern engineering values](https://cpojer.net/posts/modern-engineering-values) — Christoph Nakazawa argues for ownership, taste, strict guardrails with fast feedback, keeping context in the repo, owning core dependencies, preserving option value and more technical engineering management.
  - [Fate](https://fate.technology/) — The author's newer project referenced in the post. (not read: fetch limit)
- [I wish Deno would keep doing what it does best](https://hackers.pub/@hongminhee/2026/i-wish-deno-would-keep-doing-what-it-does-best) — Deno's appeal was a zero-config, web-standards toolchain; the author suspects commercial pressure is pushing it to chase Node.js compatibility instead.
- [What Bun can tell us about AI and open source](https://redmonk.com/sogrady/2026/06/04/bun-two-lessons/) — Bun's commits are now mostly AI-authored (peaking above 80%); Anthropic kept the MIT licence, maintenance and GitHub hosting, but the original team has largely dispersed.
- [All 17 TanStack projects in one app](https://www.youtube.com/watch?v=J4kzovOTNKw) — Jack Herrington builds one app using every TanStack library. (not read: failed)
- [Everything you need to know about source maps](https://neciudan.dev/everything-you-need-to-know-about-sourcemaps) — Guide to how source maps map built code back to the original source. (not read: fetch limit)
- [How TypeScript infers type variables](https://norswap.com/typescript-type-variable-inference/) — Inference walks argument types against parameter types, gathers covariant and contravariant candidates for each bare type parameter, then reduces each list to one type or falls back to the default or `unknown`.

### Code and tools

- [geometric.js](https://www.harryjstevens.com/geometric/) — Geometry library for polygons, bounding boxes, reflection, interpolation, rotation and polygon intersection tests, from an NYT graphics developer. (not read: fetch limit)
  - [Examples](https://www.harryjstevens.com/geometric/examples/) — Interactive demos of the API. (not read: fetch limit)
  - [Polygon intersects polygon](https://www.harryjstevens.com/geometric/examples/polygon-intersects-polygon/) — Demo of the intersection check. (not read: fetch limit)
- [Micromodal.js](https://micromodal.vercel.app/) — ~1.9 KB, WAI-ARIA-compliant modal library that handles overlay/Esc close, focus trapping, `aria-hidden` and initial focus.
  - [`<dialog>` (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog) — The native element it adds polish over. (not read: fetch limit)
- [PDFSlick 4.0](https://pdfslick.dev/) — PDF viewer for React, Solid, Svelte and vanilla JS, from simple viewing to large multi-document work with annotations. (not read: fetch limit)
  - [Demo](https://pdfslick.dev/examples/pdf-viewer-app) — Full viewer app example. (not read: fetch limit)
- [babel-plugin-zod-hoist](https://github.com/gajus/babel-plugin-zod-hoist) — Hoists Zod schema definitions to module top level so they aren't rebuilt per call, speeding validation. (not read: fetch limit)
- [eslint-plugin-functional 10.0](https://github.com/eslint-functional/eslint-plugin-functional) — Lint rules against mutation, encouraging functional style. (not read: fetch limit)
- [ts-loader 9.6](https://github.com/TypeStrong/ts-loader/releases/tag/v9.6.0) — TypeScript loader for webpack. (not read: fetch limit)
  - [ts-loader goes webpack 4 again](https://johnnyreilly.com/ts-loader-goes-webpack-4-again) — Why the release restores webpack 4 support. (not read: fetch limit)
- [Draco.js](https://github.com/mrdoob/draco.js) — Pure-JS Draco mesh loader for three.js by mrdoob. (not read: fetch limit)
  - [Demo](https://mrdoob.github.io/draco.js/#bunny.drc) — Loads the bunny mesh. (not read: fetch limit)
- [Taiga UI 5.10](https://taiga-ui.dev/) — Suite of 50+ Angular components. (not read: fetch limit)

### Elsewhere in the ecosystem

- [Mitos ASCII tool](https://mitos-pied.vercel.app/) — Oxide's tool that turns images into ASCII art and animations in a live-coding environment. (not read: fetch limit)
  - [play.core](https://play.ertdfgcvb.xyz/) — The ASCII live-coding playground it builds on. (not read: fetch limit)
- [replacements.fyi](https://replacements.fyi/) — e18e's lookup for lighter replacements of npm packages: smaller packages, code snippets or native APIs. (not read: fetch limit)
- [Obs.js demo](https://csswizardry.com/Obs.js/demo/) — Live demo of the script. (not read: fetch limit)
- [Meet your users where they are with Obs.js](https://csswizardry.com/2026/05/meet-your-users-where-they-are-with-obs-js/) — Tiny inline script that reads latency, bandwidth, Data Saver, battery, CPU and memory signals and exposes them as `<html>` classes and a `window.obs` object for adaptive UX.
- [AI versus a grue](https://www.raymondcamden.com/2026/06/02/ai-versus-a-grue) — Raymond Camden tests whether Chrome's built-in AI can play Zork I. (not read: fetch limit)

## Packages and tools

- [vite](https://www.npmjs.com/package/vite) — Frontend build tool; VoidZero joins Cloudflare, project stays MIT and vendor-neutral with a $1M ecosystem fund. · area: build-tooling
- [rolldown](https://www.npmjs.com/package/rolldown) — Rust bundler powering Vite; 1.1 released. · area: build-tooling
- [@angular/core](https://www.npmjs.com/package/@angular/core) — Angular 22: stable Signal Forms, Angular Aria, `resource`/`httpResource`, Navigation API routing. · area: frontend-ui
- [electron](https://www.npmjs.com/package/electron) — v43 beta with embedded Node.js snapshot and V8 bytecode-cached bundles. · area: runtime
- [@tanstack/table-core](https://www.npmjs.com/package/@tanstack/table-core) — Headless data-grid engine; v9 beta moves state to TanStack Store atoms. · area: frontend-ui
- [node-red](https://www.npmjs.com/package/node-red) — Low-code flow programming on Node.js; 5.0 needs Node 22.9+. · area: utilities
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 11.5 adds `hoistingLimits` and staged-publish trust evidence. · area: build-tooling
- [RunJS](https://runjs.app/) — JS/TS scratchpad desktop app; v4. · area: utilities
- [Emscripten](https://github.com/emscripten-core/emscripten) — C/C++ to WebAssembly compiler; 6.0. · area: build-tooling
- [geometric](https://www.npmjs.com/package/geometric) — Geometry functions for polygons, lines and points. · area: utilities
- [micromodal](https://www.npmjs.com/package/micromodal) — Tiny accessible modal dialog library. · area: frontend-ui
- [PDFSlick](https://pdfslick.dev/) — PDF viewer for React, Solid, Svelte and vanilla JS; 4.0. · area: frontend-ui
- [babel-plugin-zod-hoist](https://github.com/gajus/babel-plugin-zod-hoist) — Hoists Zod schemas to module scope for faster validation. · area: data-validation
- [slonik](https://www.npmjs.com/package/slonik) — Type-safe PostgreSQL client by the same author. · area: databases-orms
- [eslint-plugin-functional](https://www.npmjs.com/package/eslint-plugin-functional) — ESLint rules against mutation; v10. · area: build-tooling
- [ts-loader](https://www.npmjs.com/package/ts-loader) — TypeScript loader for webpack; 9.6 restores webpack 4 support. · area: build-tooling
- [draco.js](https://github.com/mrdoob/draco.js) — Pure-JS Draco mesh decoder for three.js. · area: frontend-ui
- [Taiga UI](https://taiga-ui.dev/) — Angular component suite; 5.10. · area: frontend-ui
- [replacements.fyi](https://replacements.fyi/) — Finds lighter alternatives to npm dependencies. · area: utilities
- [Obs.js](https://csswizardry.com/Obs.js/demo/) — Adaptive-UX script exposing network and device signals as CSS classes. · area: frontend-ui
- [Bun](https://github.com/oven-sh/bun) — JS runtime whose commits are now mostly AI-authored. · area: runtime
- [Deno](https://github.com/denoland/deno) — JS runtime; debate over chasing Node compatibility vs its zero-config identity. · area: runtime

## Worth learning next

- Run your Node.js service's dependency list through replacements.fyi and drop what native APIs now cover.
- Track the health of runtimes you depend on (contributors, governance, AI-authored share) before betting a backend on them.
- Read up on Zod schema hoisting and other validation hot-path costs in request handlers.

## Source

- Issue on the web: https://javascriptweekly.com/issues/789
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ead8bb6bf683b1)
