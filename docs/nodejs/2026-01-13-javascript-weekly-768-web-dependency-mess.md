---
title: "JavaScript Weekly #768: Can we ever fix the web dependency mess?"
source: "JavaScript Weekly"
date: 2026-01-13
topic: nodejs
tags: [javascript, dependencies, temporal, node-security, npm, iterators]
link: "https://javascriptweekly.com/issues/768"
gmail_thread: "19bb8acdbf75bf06"
---

## Summary

Issue #768 leads with Lea Verou's essay on why using dependencies on the web still needs bundlers and what web standards could do about it. It also covers Node.js security releases for every active line, Temporal arriving in Chrome 144 (with two posts on why `Date` hurts), lazy iterator helpers, reconstructing React components from a production Fiber tree with an LLM, Meta's memlab 2.0 for memory leaks, and npm's plan for staged publishing.

## Key takeaways

- Upgrade Node.js to 20.20.0, 22.22.0, 24.13.0 or 25.3.0: the January 2026 security release fixes 8 CVEs (3 high), including uninitialised `Buffer.alloc` memory under `vm` timeouts, symlinks bypassing `--allow-fs-read/--allow-fs-write`, and a malformed HTTP/2 HEADERS frame that crashes servers.
- `Date` arithmetic in local time can silently jump months (adding one month to 1 January landed on 4 March in one bug); use UTC setters now and plan to move to immutable, time-zone-aware Temporal types, which ship fully in Chrome 144.
- Iterator helpers (`.map`, `.filter`, `.take`, `.drop`, `.flatMap`, `.reduce` on iterators) process data lazily without building intermediate arrays, which saves memory on large or streaming data; they are one-shot and give no random access.
- npm is moving to staged publishing: a release waits for MFA-verified approval by a maintainer before going live, as a response to the 2025 Shai-Hulud attacks and the rocky end of classic tokens.
- `for...of` loops are now close to indexed loops in V8; only the cached-length classic loop stays clearly faster on large arrays.
- memlab finds JS memory leaks by driving a browser with Puppeteer, diffing heap snapshots and reporting retainer traces; 2.0 adds an MCP server so AI agents can investigate heaps.

## Links

- [Web dependencies are broken. Can we fix them?](https://lea.verou.me/blog/2026/web-deps/) — Lea Verou argues that, unlike Node or Python, the web makes even basic dependency use depend on bundlers, that import maps and CDNs don't close the gap, and that standards need one coherent dependency story.

### In brief

- [React Conf 2025](https://conf.react.dev/) — Conference site listing the sessions (React performance, React Native, more), speakers and sponsors; the talk and interview videos are now online.
- [Deno on the JavaScript trademark case](https://bsky.app/profile/deno.land/post/3mbuirnjqxc22) — Deno agreed to Oracle's request for a 60-day extension and says it is gathering evidence that "JavaScript" is a generic term.
- [The Concise TypeScript Book](https://github.com/gibbok/typescript-book) — Free, open-source guide to effective TypeScript, with translations and a companion site.

### Releases

- [Node.js January 2026 security releases](https://nodejs.org/en/blog/vulnerability/december-2025-security-releases) — Fixes 8 CVEs (3 high, 4 medium, 1 low) in 20.x, 22.x, 24.x and 25.x, including `vm` timeout races leaving buffers uninitialised, permission-model bypass via symlinks and an HTTP/2 crash.
- [Bun v1.3.6](https://bun.com/blog/bun-v1.3.6) — Adds `Bun.Archive` for creating and extracting (gzipped) tarballs, `Bun.JSONC` for JSON with comments, a `metafile` option and virtual `files` in `Bun.build`, plus many fixes.
- [pnpm 10.28](https://pnpm.io/blog/releases/10.28) — New `beforePacking` hook to rewrite `package.json` only in the published tarball, filtered installs made as fast as full installs, and `requiredScripts` in `pnpm-workspace.yaml`.
- [Angular v21.1.0-rc.0](https://github.com/angular/angular/releases/tag/v21.1.0-rc.0) — Pre-release with custom image-loader transforms, multiple-case `@switch` matching, spread/rest in template expressions, a `[formField]` directive and experimental Navigation API support in the router.
- [Ember 6.9](https://blog.emberjs.com/ember-released-6-9/) — Internal changes and fixes only; 6.8 becomes LTS, and Ember CLI drops Node below 20.19.
- [ESLint v10.0.0-rc.0](https://eslint.org/blog/2026/01/eslint-v10.0.0-rc.0-released/) — Release candidate for v10 with RuleTester improvements (`requireData`, better failure locations) and a `countThis` option for `max-params`; install with the `next` tag.
- [Rspack 1.7](https://rspack.rs/blog/announcing-1-7) — Stabilisation release before 2.0: better SWC plugin compatibility, importing assets as bytes, lazy compilation on by default, and Rsbuild 1.7 / Rsdoctor 1.4 updates.

### Articles and videos

- [Date is out, Temporal is in](https://piccalil.li/blog/date-is-out-and-temporal-is-in/) — Walks through `Date`'s inconsistent parsing, missing time zones and mutability, and shows Temporal's immutable, explicit types as the fix.
- [Temporal documentation (TC39)](https://tc39.es/proposal-temporal/docs/) — Reference for `Temporal.Instant`, `ZonedDateTime` and the Plain types, with full time zone/DST handling, strict parsing and non-Gregorian calendars.
- [Fixing JavaScript Date: getting started](https://maggiepint.com/2017/04/09/fixing-javascript-date-getting-started/) — 2017 post on how the Temporal effort began and why `Date`'s 1995 design (no time zones, bad parsing, mutability, DST surprises) could not be patched.
- [Temporal browser support (caniuse)](https://caniuse.com/temporal) — Support table; it now lists Chrome and Edge 144+, Firefox 139+ and Safari 27.3+.
- [Chrome 144 beta](https://developer.chrome.com/blog/chrome-144-beta#the_temporal_api) — Beta notes covering Temporal plus CSS anchor-positioning and find-in-page highlight changes, a `<geolocation>` element and deprecation of Privacy Sandbox APIs.
- [Temporal polyfill](https://github.com/js-temporal/temporal-polyfill) — ISC-licensed polyfill for Temporal, still marked as under construction and not production-ready.
- [How wrong can a JavaScript date calculation go?](https://philna.sh/blog/2026/01/11/javascript-date-calculation/) — A month-addition bug caused by local time zones, fixed with `setUTCMonth`/`setUTCDate`, and how Temporal avoids it.
- [Stop turning everything into arrays](https://allthingssmitty.com/2026/01/12/stop-turning-everything-into-arrays-and-do-less-work-instead/) — Makes the case for lazy iterator helpers over chained array methods for big lists and streams, and lists where arrays are still the right tool.
- [Iterator helpers (V8)](https://v8.dev/features/iterator-helpers) — V8's explainer for the new `Iterator.prototype` methods: map, filter, take, drop, flatMap, reduce, toArray, forEach, some, every and find.
- [How to 'steal' any React component](https://fant.io/react/) — Uses the React Fiber tree to find which component rendered a DOM node, collects examples of its props and output, then has an LLM reconstruct the component.
- [React Fiber architecture](https://github.com/acdlite/react-fiber-architecture) — Unofficial guide to React's Fiber reconciler, which splits rendering into pausable, prioritised units of work.
- [JavaScript's for-of loops are actually fast](https://waspdev.com/articles/2026-01-01/javascript-for-of-loops-are-actually-fast) — Benchmarks in V8 showing `for...of` close to indexed loops, with the cached-length classic loop still fastest on large arrays.
- [Why ARM has a 'JavaScript instruction'](https://notnotp.com/notes/til-why-arm-has-a-js-instruction/) — ARMv8.3's `FJCVTZS` converts float64 to int32 with JavaScript's `ToInt32` semantics (NaN and Infinity become 0), so engines no longer handle those cases in software.
- [How I write custom elements with lit-html](https://frontendmasters.com/blog/custom-elements-with-lit-html/) — Builds a stateless textarea wrapper and a stateful card component with lit-html templates instead of `innerHTML`.
- [document.currentScript is more useful than I thought](https://frontendmasters.com/blog/document-currentscript-is-more-useful-than-i-thought/) — Chris Coyier on uses of the script element reference. (not read: failed)
- [What happened (and what's happening) to WebAssembly](https://emnudge.dev/blog/what-happened-to-webassembly/) — Argues Wasm quietly succeeded as a compile target inside products like Figma and Godot, and explains what it is and isn't.

### Code and tools

- [memlab](https://facebook.github.io/memlab/) — Leak detection for browser and Node.js apps via Puppeteer-driven scenarios and heap-snapshot diffs, with a heap traversal API, CLI and an MCP server for AI clients.
- [MemLab announcement (2022)](https://engineering.fb.com/2022/09/12/open-source/memlab/) — Meta's original post on why it built memlab for its SPAs and how heap diffing and retainer traces cut out-of-memory crashes.
- [Ohm](https://ohmjs.org/) — PEG-based parsing toolkit with left recursion, grammar inheritance, grammars kept separate from semantic actions, and an online grammar editor.
- [alphaTab 1.8 release notes](https://alphatab.net/docs/releases/release1_8) — Music notation and guitar tab renderer; 1.8.x adds notation labels, incremental re-rendering and player fixes.

### Elsewhere

- [Linus Torvalds is vibe coding now](https://www.zdnet.com/article/linus-torvalds-vibe-coding-ai/) — News piece on Torvalds using Google's Antigravity. (not read: failed)
- [AudioNoise](https://github.com/torvalds/AudioNoise) — Torvalds' toy digital audio effects repo for learning DSP; its README says the Python visualiser was mostly vibe-coded with Antigravity.
- [npm to implement staged publishing](https://socket.dev/blog/npm-to-implement-staged-publishing) — Socket explains npm's planned review step with MFA-verified owner approval before a release goes live, after Shai-Hulud and the classic-token migration.
- [Astro 2025 year in review](https://astro.build/blog/year-in-review-2025/) — 113 releases, about 55k GitHub stars and 900k+ weekly downloads, plus live content collections, responsive images and Fonts and Sessions APIs.
- [How Markdown took over the world](https://www.anildash.com/2026/01/09/how-markdown-took-over-the-world/) — Anil Dash on Markdown's 2004 origin with John Gruber and why it spread to nearly every writing tool.
- [State of HTML 2025](https://2025.stateofhtml.com/en-US/) — Survey results on forms, graphics, performance and accessibility features and developers' pain points.
- [Deno published on PyPI](https://github.com/denoland/deno/issues/31254) — Issue about the community `deno` package on PyPI; the Deno team later took over publishing it as part of releases.
- [Bun's JavaScriptCore contributions](https://x.com/bunjavascript/status/2010933884196962724) — Bun says it was the third-largest JavaScriptCore contributor in 2025. (not read: failed)

## Packages and tools

- [Node.js](https://nodejs.org/) — Security releases 20.20.0, 22.22.0, 24.13.0 and 25.3.0. · area: runtime
- [Bun](https://bun.com/) — Runtime; 1.3.6 adds `Bun.Archive` and `Bun.JSONC`. · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 10.28 adds the `beforePacking` hook. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — Linter; v10.0.0-rc.0 is out for testing. · area: build-tooling
- [@rspack/core](https://www.npmjs.com/package/@rspack/core) — Rust-based webpack-compatible bundler; 1.7 enables lazy compilation by default. · area: build-tooling
- [@angular/core](https://www.npmjs.com/package/@angular/core) — Angular; 21.1 rc adds template spread syntax and `[formField]`. · area: frontend-ui
- [ember-source](https://www.npmjs.com/package/ember-source) — Ember.js 6.9; 6.8 is the new LTS. · area: frontend-ui
- [temporal-polyfill](https://github.com/js-temporal/temporal-polyfill) — Polyfill for the Temporal date/time API. · area: utilities
- [memlab](https://www.npmjs.com/package/memlab) — Meta's JS memory-leak detection framework, now 2.0. · area: testing
- [fabric](https://www.npmjs.com/package/fabric) — Fabric.js 7.1, interactive object model over HTML5 canvas, also works in Node. · area: frontend-ui
- [ohm-js](https://www.npmjs.com/package/ohm-js) — PEG parser toolkit for interpreters, compilers and analysis tools. · area: utilities
- [@donedeal0/superdiff](https://www.npmjs.com/package/@donedeal0/superdiff) — Diffs two objects or arrays; 3.2 adds streamed input and worker-based diffing. · area: utilities
- [JavaScriptKit](https://github.com/swiftwasm/JavaScriptKit) — Swift framework for calling JavaScript through WebAssembly; 0.38. · area: utilities
- [@coderline/alphatab](https://www.npmjs.com/package/@coderline/alphatab) — Music notation and guitar tab rendering; 1.8. · area: frontend-ui
- [neo.mjs](https://github.com/neomjs/neo) — Multi-threaded web application engine; v11.20. · area: frontend-ui
- [monio](https://github.com/getify/monio) — Kyle Simpson's IO monad library; 0.70.0. · area: utilities
- [antd](https://www.npmjs.com/package/antd) — Ant Design React UI library; 6.2. · area: frontend-ui
- [@xstyled/styled-components](https://www.npmjs.com/package/@xstyled/styled-components) — Utility-first CSS-in-JS for React; 4.1. · area: frontend-ui
- [Jint](https://github.com/sebastienros/jint) — JavaScript interpreter for .NET; 4.5. · area: runtime
- [lit-html](https://www.npmjs.com/package/lit-html) — Template library used to build custom elements without `innerHTML`. · area: frontend-ui

## Worth learning next

- Patch every Node.js service to the January 2026 security releases and check whether any code relies on `vm` timeouts or the permission model.
- Replace `Date` arithmetic in date-heavy backend code (billing cycles, statement periods) with Temporal or UTC-only helpers, and add tests around month ends and DST.
- Use memlab or heap-snapshot diffs to hunt a memory leak in a long-running Node.js process.

## Source

- Issue on the web: https://javascriptweekly.com/issues/768
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb8acdbf75bf06)
