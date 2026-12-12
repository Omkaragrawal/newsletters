---
title: "JavaScript Weekly #812: Bundler-free npm imports in the browser"
source: "JavaScript Weekly"
date: 2026-11-25
topic: nodejs
tags: [javascript, import-maps, npm, tooling, supply-chain-security]
link: "https://javascriptweekly.com/issues/812"
gmail_thread: "1a20eda7c668f5fa"
---

## Summary

This week's lead is nudeps, a tool from Lea Verou and Dmitry Sharabin that lets you npm install a package and import it by name in the browser with no bundler, by generating and maintaining an import map. The rest covers JS engines vs runtimes, the TC39 agenda, runtime and tooling releases (Bun 1.4.5 security fixes, webpack 5.113, NestJS 12.6, Solid 2.0), vlt's public npm mirror, and an active campaign exploiting unpatched React/Next.js servers.

## Key takeaways

- nudeps (`npx nudeps install` plus an import map script tag) gives bundler-like bare-specifier imports in the browser while keeping the import map up to date.
- A JavaScript engine (the language) differs from its host runtime (I/O, timers, modules); implementations draw that line in different places.
- TC39's next meeting has text imports up for stage 4, immutable ArrayBuffers for stage 3 and AbortController-based cancellation for stage 2.
- Bun 1.4.5 is a security release (HTTP/3, TLS, DNS, Zstandard) touching Bun.serve, fetch and several `node:` modules; NestJS 12.6 also shipped.
- vlt's npm mirror is now open with no account; serving slimmer package metadata reportedly cuts clean installs by 20-70%.
- Hijacked GitHub accounts are being used to exploit servers unpatched against React/Next.js flaws and publish stolen credentials; check your exposure.
- Replay Node 26 is a time-travel build of Node.js that records a run for later debugging (Linux x86-64 only).

## Links

### Lead stories

- [Nudeps: npm dependencies without a bundler](https://lea.verou.me/blog/2026/nudeps/) — Lea Verou introduces a tool that keeps an import map in sync with your installed npm packages so the browser can load them directly, with very little setup.
- [Nudeps demos](https://nudeps.dev/demos/) — Example pages, such as loading Bootstrap Icons through a client_modules alias, that show the import map approach working.
- [Web Dependencies are Broken](https://lea.verou.me/blog/2026/web-deps/) — The companion essay argues the web platform has no real dependency management and calls for specifiers for every resource type, stronger import maps and server-side mapping.
- [jQuery 4.1.0 and 3.8.0 released](https://blog.jquery.com/2026/11/17/jquery-4-1-0-and-3-8-0-released-passing-the-torch/) — 4.1 adds responseURL on jqXHR, serialization of form-associated custom elements and a faster uniqueSort; 3.8 backports fixes, supports hidden=until-found and is the last planned 3.x feature release.
- [State of JS 2025: other tools](https://2025.stateofjs.com/en-US/other-tools/) — Survey rankings of the non-framework libraries and utilities developers use, where jQuery still appears.
- [W3Techs: jQuery usage](https://w3techs.com/technologies/details/js-jquery) — Usage statistics showing jQuery on about 61.5% of all websites.

### In brief

- [New in DevTools: source map scopes](https://developer.chrome.com/blog/new-in-devtools-december-2026#sources_original_scopes_view_stack_traces_and_expression_evaluation_with_ecma-426_source_map_scopes) — Chrome 157 and 158 DevTools use ECMA-426 scope data to show original variable names in the Scope pane, stack traces and console evaluation, alongside DevTools MCP updates and AI-assisted Lighthouse audits.
- [Source map scopes proposal](https://github.com/tc39/ecma426/blob/main/proposals/scopes.md) — Spec text for a new scopes field in source maps that lets debuggers rebuild original frames and variables.
- [TC39 November 2026 agenda](https://github.com/tc39/agendas/blob/main/2026/11.md) — Agenda for the 117th TC39 meeting, held remotely from Nov 30 to Dec 3, with advancement requests due Nov 20.
- [Import Text proposal](https://github.com/tc39/proposal-import-text) — Lets you import a file's contents as a string with a type text import attribute; the repo listed it at Stage 3 at the time.
- [Immutable ArrayBuffer proposal](https://github.com/tc39/proposal-immutable-arraybuffer) — Adds transferToImmutable, sliceToImmutable and an immutable getter so buffers can be frozen safely.
- [Cancellation proposal](https://github.com/tc39/proposal-cancellation) — A Stage 1 effort to give JavaScript a native, user-controlled cancellation primitive.
- [Ladybird](https://ladybird.org/) — The independent, non-profit browser built on its own engine rather than Chromium, Gecko or WebKit.
- [Ladybird alpha](https://ladybird.org/posts/alpha/) — The first alpha for macOS and Linux, aimed at early adopters and shipping with automatic updates.
- [Simon Willison tries Ladybird](https://simonwillison.net/2026/Nov/23/ladybird/) — Finds it fast and able to render most sites, though Datasette Lite failed because of a service worker error.

### Releases

- [webpack 5.113](https://webpack.js.org/blog/2026-11-19-webpack-5-113/) — Adds style module scoping in HTML, SVG optimization, a sourceTest option, tree shaking for CommonJS and output.allowOutside.
- [CSS and HTML are built in](https://webpack.js.org/blog/2026-11-16-css-and-html-are-built-in/) — Since 5.109 webpack handles CSS and HTML natively, so css-loader, html-webpack-plugin and similar plugins are deprecated, with codemods to migrate.
- [Bun 1.4.5](https://bun.com/blog/bun-v1.4.5) — Security fixes for HTTP/3, TLS and DNS, updated lsquic, c-ares, SQLite, llhttp and BoringSSL, and fixes to node:quic and crypto.
- [Jimp 2.0](https://github.com/jimp-dev/jimp/releases/tag/v2.0.0) — The pure-JS image library gains animated GIF and multi-page TIFF, new formats such as JPEG XL and SVG, font printing and new transforms, and now needs Node 22 with several changes to pixel math.
- [Nuxt 4.7](https://nuxt.com/blog/v4-7) — Lets you try Nitro v3, adds experimental WebMCP support, shows type and lint problems in the dev overlay and validates runtime config against a schema.
- [DOMPurify](https://github.com/cure53/DOMPurify) — Repository of the HTML, MathML and SVG sanitizer used to prevent XSS; the page still showed 3.4.x notes, so the 3.5 changes were not visible there.
- [Redux Toolkit 2.15](https://github.com/reduxjs/redux-toolkit/releases/tag/v2.15.0) — Gives each store its own RTK Query middleware state, makes initiate() promises resolve to their own request, and adds options such as function-based pollingInterval and getRunningQuery.
- [NestJS 12.6](https://github.com/nestjs/nest/releases/tag/v12.6.0) — NestFactory.create() now infers the app type from the adapter, and the release adds opt-in graceful shutdown for WebSockets and a grace period for gRPC.
- [vlt 1.8.1](https://www.vlt.io/blog/vlt-1-8-1) — The package manager skips rebuilding its dependency graph when nothing changed and fixes lockfile, pack and publish issues.

### Articles and videos

- [Engines vs Runtimes: what runs your JavaScript](https://blog.stdlib.io/what-runs-your-javascript/) — Explains that an engine only executes code, while a runtime such as Node, Deno or a browser adds I/O, the event loop and other host features.
- [The JavaScript engines zoo](https://zoo.js.org/) — Per the newsletter, a big comparison table of 139 JavaScript engines; only the page title loaded. (not read: failed)
- [Why I Switched to Vite+](https://www.bencodezen.io/blog/why-i-switched-to-vite-plus) — On a 97k-line codebase, formatting, linting and type checking dropped from 26.4 seconds to 4.5 seconds; the toolchain is open source and optional.
- [Vite+](https://viteplus.dev/) — An MIT-licensed unified toolchain that wraps Vite, Vitest, Oxlint and Oxfmt behind one vp command.
- [Svelte custom renderers](https://svelte.dev/docs/svelte/custom-renderers) — Experimental docs on pointing Svelte's output at non-DOM targets by supplying a small renderer object.
- [Svelte 5.59](https://github.com/sveltejs/svelte/releases/tag/svelte@5.59.0) — The release that lands the custom renderer API; the notes list just that one feature.
- [gpuix-svelte](https://gpuix-svelte.stanislav.garden/) — Turns Svelte components into native desktop apps rendered with GPUI, with no browser engine underneath.
- [GPUI](https://gpui.rs/) — The GPU-accelerated Rust UI framework from the team behind the Zed editor.
- [Bypassing the iOS Safari 60 FPS limit](https://rida.dev/blog/bypassing-ios-safari-60-fps-limit) — Moving canvas rendering to an OffscreenCanvas with transferControlToOffscreen lets animations reach 120 FPS on iOS Safari.
- [Removing Moment.js](https://medhat.dev/blog/removing-moment-js/) — A team wrapped date handling in a facade package, migrated about 500 files through lint-enforced PRs and used golden tests against Moment to confirm identical output.
- [Chrome prerendering is weird](https://tombennet.dev/blog/chrome-prerendering-is-weird) — Chrome may prerender the top address bar suggestion, running its JavaScript and writing localStorage even in Incognito, which broke an onboarding flow.
- [What is new in Angular 22.3](https://blog.ninja-squad.com/2026/11/18/what-is-new-angular-22.3) — Covers the Rust-based compiler, a library builder, router error boundaries, the QUERY HTTP method and view transitions becoming stable.

### Code and tools

- [Component Party: Solid 1 vs Solid 2](https://component-party.dev/compare/solid1-vs-solid2/) — Shows 22 common examples side by side, 8 of which change between the two major versions.
- [Component Party](https://component-party.dev/?f=react-vue3-svelte5-angularRenaissance-lit) — The general site for comparing how frameworks express the same component patterns.
- [Solid 2.0: The Long Hold](https://www.solidjs.com/blog/solid-2-0-the-long-hold) — Explains why 2.0 put async into the reactive graph, added server functions with RPC and streaming and diagnostics for agents, removed createResource and createMutable, and retired SolidStart.
- [SolidStart](https://start.solidjs.com/) — The meta-framework whose features now live in Solid 2 itself; it continues to support Solid 1.
- [The Metaframework is Dead](https://www.youtube.com/watch?v=DAmvChHdqbk) — Ryan Carniato's roughly 20-minute ViteConf 2026 talk: there will be no SolidStart 3, and server functions, single-flight mutations and file routing come from Vite plugins instead.
- [A free public npm mirror](https://vlt.io/blog/free-public-npm-mirror) — vlt offers a free, no-account npm mirror that works with npm, pnpm, Yarn, Bun and Deno, used by default in vlt since 1.8.0, with usage limits.
- [Registry metadata 70% smaller](https://www.vlt.io/blog/registry-metadata-70-percent-smaller) — Trimmed packuments drop signatures, shasums and attestations, and a stable query parameter returns only stable versions.
- [Astrobook](https://github.com/ocavue/astrobook) — An MIT Astro integration that reads .stories files (a subset of CSF3) to give you a lightweight Storybook alternative.
- [Astrobook demo](https://astrobook.pages.dev/) — Live examples of components from seven frameworks rendered by Astrobook.
- [melonJS 20.17](https://github.com/melonjs/melonJS/releases/tag/20.17.0) — Draws isometric, staggered and hexagonal Tiled maps on the GPU, cutting main-thread time per layer by up to 98%, and adds sprite-shaped mask transitions and new effects.
- [Replay for Node 26](https://replay.io/blog/replay-node-26) — Time-travel recording of Node 26 programs is generally available on Linux x86-64, with debugging through Replay MCP or DevTools.
- [Frappe Charts 2.3](https://github.com/frappe/charts/releases/tag/v2.3.0) — Adds axis titles, hideable axes, rotated x labels, side legends for pie and donut charts and parent-relative height, plus several bug fixes.
- [OpenSheetMusicDisplay 3.0](https://github.com/opensheetmusicdisplay/opensheetmusicdisplay/releases/tag/3.0.0) — Faster rendering, 31 fixes and a destroy() method, while removing deprecated APIs, no longer patching Array.prototype and dropping vexflow and loglevel as installed dependencies.
- [jest-dom 8.0](https://github.com/testing-library/jest-dom/releases/tag/v8.0.0) — Adds support for Vitest 5 and drops support for older Vitest versions.
- [Svelte Flow 2](https://xyflow.com/blog/svelte-flow-2-major-release) — New onnodeschange and onedgeschange callbacks, no more $derived wrapper, a changeParent helper, automatic dark mode and a CSS layer.

### Elsewhere in the ecosystem

- [React Anatomy](https://react-anatomy.com/) — An open-source Chrome and Firefox DevTools extension that shows a React app's component tree as 3D layers with props.
- [React Anatomy demo](https://react-anatomy.com/#demo) — An interactive demo of the 3D layer view.
- [React2Steal](https://opensourcemalware.com/blog/react2steal-github-actions) — A GitHub Actions based attack framework exploits React2Shell and a Next.js middleware flaw to dump environment variables and credentials into public repos.
- [React2Steal: what to check](https://www.chainguard.dev/unchained/react2steal-what-it-is-and-what-to-check) — Chainguard's checklist: patch, search logs for repeated middleware subrequest headers and image requests to cloud metadata, look for suspicious ci-wk repos and a wfx-docs branch, and review AI tooling use.
- [State of JavaScript 2026 survey](https://survey.devographics.com/en-US/survey/state-of-js/2026) — The annual survey looking back at a decade of JavaScript, open from Nov 5 to Dec 5, 2026, with all results to be published openly.
- [State of HTML 2026 results](https://2026.stateofhtml.com/en-US/) — Results of the HTML survey that ran from Oct 1 to Nov 1.
- [State of HTML 2026 conclusion](https://2026.stateofhtml.com/en-US/conclusion/) — Highlights that dialog, popover and customizable select are paying off, datalist is underused and accessibility is a top concern.

## Packages and tools

- [nudeps](https://www.npmjs.com/package/nudeps) — Keeps an import map in sync with npm dependencies so browsers can load them without a bundler · area: build-tooling
- [jquery](https://www.npmjs.com/package/jquery) — DOM library; 4.1 adds responseURL and form-associated custom element serialization, 3.8 is the last 3.x feature release · area: frontend-ui
- [Ladybird](https://ladybird.org/) — Independent browser engine and browser, now in alpha for macOS and Linux · area: frontend-ui
- [webpack](https://www.npmjs.com/package/webpack) — Bundler; 5.113 adds CommonJS tree shaking and SVG optimization, with CSS and HTML built in · area: build-tooling
- [bun](https://bun.com/) — JavaScript runtime and toolkit; 1.4.5 is a security release for HTTP/3, TLS and DNS · area: runtime
- [jimp](https://www.npmjs.com/package/jimp) — Pure JavaScript image processing; 2.0 adds GIF, TIFF and new formats and needs Node 22 · area: utilities
- [nuxt](https://www.npmjs.com/package/nuxt) — Vue meta-framework; 4.7 adds a Nitro v3 trial and experimental WebMCP · area: web-frameworks
- [dompurify](https://www.npmjs.com/package/dompurify) — HTML sanitizer against XSS; 3.5 released · area: security
- [@reduxjs/toolkit](https://www.npmjs.com/package/@reduxjs/toolkit) — Redux toolkit and RTK Query; 2.15 gives each store its own query middleware state · area: frontend-ui
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — Node server framework; 12.6 infers app type from the adapter and adds graceful shutdown options · area: web-frameworks
- [vlt](https://www.npmjs.com/package/vlt) — Package manager and registry client; 1.8.1 skips needless graph rebuilds, plus a free public npm mirror · area: build-tooling
- [vite-plus](https://viteplus.dev/) — Unified toolchain bundling Vite, Vitest, Oxlint and Oxfmt behind the vp CLI · area: build-tooling
- [svelte](https://www.npmjs.com/package/svelte) — UI compiler; 5.59 adds the experimental custom renderer API · area: web-frameworks
- [gpuix-svelte](https://gpuix-svelte.stanislav.garden/) — Renders Svelte apps as native desktop apps through GPUI · area: frontend-ui
- [GPUI](https://gpui.rs/) — GPU-accelerated Rust UI framework from the Zed team · area: frontend-ui
- [@angular/core](https://www.npmjs.com/package/@angular/core) — Angular framework; 22.3 brings a Rust compiler, router error boundaries and stable view transitions · area: web-frameworks
- [solid-js](https://www.npmjs.com/package/solid-js) — Reactive UI library; 2.0 folds SolidStart features into the core and Vite plugins · area: web-frameworks
- [@solidjs/start](https://www.npmjs.com/package/@solidjs/start) — SolidStart meta-framework, retired for Solid 2 but still supporting Solid 1 · area: web-frameworks
- [astrobook](https://www.npmjs.com/package/astrobook) — Astro integration that renders CSF3-style stories as a lightweight component catalog · area: frontend-ui
- [melonjs](https://www.npmjs.com/package/melonjs) — HTML5 game engine; 20.17 renders Tiled maps on the GPU and adds new effects · area: frontend-ui
- [Replay](https://replay.io/) — Time-travel debugger; Node 26 recording is now generally available · area: observability
- [frappe-charts](https://www.npmjs.com/package/frappe-charts) — SVG charting library; 2.3 adds axis titles, hideable axes and rotated labels · area: frontend-ui
- [opensheetmusicdisplay](https://www.npmjs.com/package/opensheetmusicdisplay) — Renders MusicXML sheet music in the browser; 3.0 removes deprecated APIs and adds destroy() · area: frontend-ui
- [@testing-library/jest-dom](https://www.npmjs.com/package/@testing-library/jest-dom) — Custom DOM matchers for tests; 8.0 supports Vitest 5 and drops older Vitest · area: testing
- [@xyflow/svelte](https://www.npmjs.com/package/@xyflow/svelte) — Svelte Flow node-graph library; 2.0 adds change callbacks and drops the $derived wrapper · area: frontend-ui
- [React Anatomy](https://react-anatomy.com/) — DevTools extension that visualises React component trees as 3D layers · area: frontend-ui

## Worth learning next

- The TC39 cancellation proposal and how it compares with AbortController patterns in Node.js services.
- Faster CI installs with alternative registries and mirrors, and the supply-chain risks of switching.

## Source

- Issue on the web: https://javascriptweekly.com/issues/812
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20eda7c668f5fa)
