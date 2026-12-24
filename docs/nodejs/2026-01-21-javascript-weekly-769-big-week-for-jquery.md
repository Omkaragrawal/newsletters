---
title: "A big week for jQuery"
source: "JavaScript Weekly"
date: 2026-01-21
topic: nodejs
tags: [javascript, release-notes, esm, digest, security]
link: "https://javascriptweekly.com/issues/769"
gmail_thread: "19bdcc955e7ad762"
---

## Summary

JavaScript Weekly #769 leads with jQuery 4.0 (ES modules, IE 10 and older dropped) and the Astro team joining Cloudflare. For backend readers the key release is Node.js 25.4.0, which marks `require(esm)` and the module compile cache stable and adds a global HTTP proxy from environment variables. Elsewhere: Svelte patched five vulnerabilities, Aspire 13 makes JavaScript a first-class citizen for orchestrating distributed apps, VS Code explains its Rust/WASM client-side docs search, and a long post argues it is time to leave MySQL for MariaDB.

## Key takeaways

- Node.js 25.4.0 makes `require(esm)` stable (with `--require-module` / `--no-require-module` flags), so CommonJS code can load ES modules without dynamic `import()`; the module compile cache is also stable.
- Node 25.4.0 adds `http.setGlobalProxyFromEnv()` to honour proxy environment variables globally, and `events.listenerCount()` now accepts EventTargets.
- Svelte's advisories cover denial-of-service via `devalue.parse` and the Remote Functions deserializer, an SSRF risk in prerendering and an XSS in hydratable; any app that deserialises untrusted payloads with devalue should upgrade.
- VS Code's docfind builds a keyword index (RAKE keywords in a finite state transducer, FSST-compressed text) into a WASM module: about 2.7 MB Brotli for ~3,700 docs with ~0.4 ms queries, no search server needed.
- MySQL critique: development under Oracle is effectively closed, with regressions, few features and sparse CVE detail; MariaDB is the easiest drop-in alternative.
- Ryan Dahl claims "the era of humans writing code is over"; the editor is sceptical.

## Links

### Headlines

- [jQuery 4.0 released](https://blog.jquery.com/2026/01/17/jquery-4-0-0/) — Twenty years on, jQuery moves its source to ES modules and drops IE 10 and older. (not read: fetch limit)
- [jQuery usage statistics (W3Techs)](https://w3techs.com/technologies/details/js-jquery) — Shows how widely jQuery is still deployed on websites. (not read: fetch limit)
- [jQuery Migrate](https://github.com/jquery/jquery-migrate/) — Official tool that restores removed APIs and warns during upgrades. (not read: fetch limit)
- [You Might Not Need jQuery](https://youmightnotneedjquery.com/) — Side-by-side native DOM equivalents of common jQuery calls. (not read: fetch limit)
- [Astro is joining Cloudflare](https://blog.cloudflare.com/astro-joins-cloudflare/) — The Astro team moves to Cloudflare; the framework stays open and multi-host. (not read: fetch limit)
- [Astro](https://astro.build/) — Content-focused web framework. (not read: fetch limit)
- [Astro 6 beta](https://astro.build/blog/astro-6-beta/) — The next major version is available for testing. (not read: fetch limit)

### In brief

- [Temporal Playground](https://temporal-playground.vercel.app/) — Online sandbox for trying the Temporal date/time API. (not read: fetch limit)
- [Temporal (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal) — Reference docs for the Temporal API. (not read: fetch limit)
- [CVEs affecting the Svelte ecosystem](https://svelte.dev/blog/cves-affecting-the-svelte-ecosystem) — Patches for devalue, svelte, @sveltejs/kit and @sveltejs/adapter-node: DoS via resource exhaustion in devalue.parse and the Remote Functions deserializer, DoS and SSRF in prerendering, and XSS in svelte's hydratable feature.
- [Ryan Dahl on X](https://x.com/rough__sea/status/2013280952370573666) — Says humans writing syntax directly is no longer the job of software engineers. (not read: failed)

### Releases

- [Electron 40.0](https://www.electronjs.org/blog/electron-40-0) — Upgrades to Chromium 144, V8 14.4 and Node 24.11.1. (not read: fetch limit)
- [Node.js v25.4.0 (Current)](https://nodejs.org/en/blog/release/v25.4.0) — Stable `require(esm)` with new `--require-module` flags, stable module compile cache, `http.setGlobalProxyFromEnv()`, and EventTarget support in `events.listenerCount()`.
- [React Native Windows 0.81](https://devblogs.microsoft.com/react-native/%f0%9f%9a%80react-native-windows-v0-81-is-here/) — New React Native for Windows release. (not read: fetch limit)
- [Aurelia 2 RC](https://aurelia.io/blog/2026/1/14/aurelia-2-release-candidate/) — Release candidate of the Aurelia 2 framework. (not read: fetch limit)
- [Deno 2.6.5](https://github.com/denoland/deno/releases/tag/v2.6.5) — Patch release of Deno. (not read: fetch limit)

### Articles and videos

- [ASCII characters are not pixels: a deep dive into ASCII rendering](https://alexharri.com/blog/ascii-rendering) — Algorithms and demos for high-quality ASCII-art rendering in JavaScript. (not read: fetch limit)
- [JavaScript now a first-class citizen in Aspire](https://devblogs.microsoft.com/aspire/aspire-for-javascript-developers/) — Aspire 13 runs Vite and full-stack JS apps with service discovery, telemetry and production containers. (not read: fetch limit)
- [Aspire](https://aspire.dev/) — Microsoft's framework for orchestrating distributed apps locally and in deployment. (not read: fetch limit)
- [What's new in Aspire 13](https://aspire.dev/whats-new/aspire-13/) — Release notes for the version that adds first-class JavaScript. (not read: fetch limit)
- [Introducing the `<geolocation>` element](https://developer.chrome.com/blog/geolocation-html-element) — Chrome 144's declarative element for requesting location instead of a script-triggered prompt. (not read: fetch limit)
- [Bootstrapping Bun](https://walters.app/blog/bootstrapping-bun) — Running Bun's build without relying on its usual binary dependencies, including Bun itself. (not read: fetch limit)
- [Building a scroll-driven dual-wave text animation with GSAP](https://tympanus.net/codrops/2026/01/15/building-a-scroll-driven-dual-wave-text-animation-with-gsap/) — Codrops tutorial. (not read: fetch limit)
- [How the Electron team improved window resize behavior](https://www.electronjs.org/blog/tech-talk-window-resize-behavior) — Tech talk write-up on fixing resize rendering. (not read: fetch limit)
- [How to learn to build apps in 2026](https://medium.com/effortless-programming/how-to-learn-to-build-apps-in-2025-2293d340886b) — Eric Elliott's learning roadmap. (not read: fetch limit)

### Code and tools

- [Starry Night](https://github.com/wooorm/starry-night) — GitHub-like syntax highlighting for hundreds of languages (3.9). (not read: fetch limit)
- [Starry Night web demo](https://peterc.org/misc/starrydemo.html) — Basic browser demo by the editor. (not read: fetch limit)
- [Extension.js](https://extension.js.org/) — Cross-browser extension framework without manual build config (v3). (not read: fetch limit)
- [React Aria](https://react-aria.adobe.com/) — Adobe's accessible React components with a new docs site. (not read: fetch limit)
- [localspace](https://github.com/unadlib/localspace) — Modern localForage-compatible storage toolkit for browsers. (not read: fetch limit)
- [localForage](https://github.com/localForage/localForage) — The older, now unmaintained storage wrapper localspace replaces. (not read: fetch limit)
- [p5.js v2.2](https://github.com/processing/p5.js/releases/tag/v2.2.0) — Creative-coding library with WebGPU mode in core. (not read: fetch limit)
- [p5.js WebGPU explainer](https://www.davepagurek.com/blog/p5-webgpu/) — How the WebGPU mode works. (not read: fetch limit)
- [p5.js WebGPU contributor docs](https://github.com/processing/p5.js/blob/dev-2.0/contributor_docs/webgpu.md) — Internals of the WebGPU renderer. (not read: fetch limit)
- [Mediabunny 1.29.0](https://github.com/Vanilagy/mediabunny/releases/tag/v1.29.0) — TypeScript media toolkit adds MPEG-TS read/write. (not read: fetch limit)
- [Mediabunny examples](https://mediabunny.dev/examples) — Demo site. (not read: fetch limit)
- [Prettier 3.8](https://prettier.io/blog/2026/01/14/3.8.0) — Adds full Angular 21.1 support. (not read: fetch limit)
- [Angular 21.1 key features](https://angular.love/angular-21-1-key-features-and-improvements) — Overview of the Angular release Prettier now supports. (not read: fetch limit)
- [LogTape 2.0](https://logtape.org/) — Logging library for all major JS runtimes. (not read: fetch limit)
- [LogTape 2.0 changelog](https://github.com/dahlia/logtape/blob/main/CHANGES.md#version-200) — What changed in 2.0. (not read: fetch limit)
- [vue-tel-input](https://github.com/iamstevendao/vue-tel-input) — Phone number input for Vue (9.6). (not read: fetch limit)
- [vue-tel-input demo](https://iamstevendao.com/vue-tel-input/) — Live demo. (not read: fetch limit)
- [d3-3d 2.0](https://github.com/Niekes/d3-3d) — D3 visualisations projected into 3D. (not read: fetch limit)
- [Convert 6.0](https://github.com/jonahsnider/convert) — Small, fast, type-safe unit conversion library. (not read: fetch limit)
- [SuperDiff 4.0](https://github.com/DoneDeal0/superdiff/releases/tag/v4.0.0) — Readable diffs for arrays and objects. (not read: fetch limit)
- [Jasmine 6.0](https://github.com/jasmine/jasmine/blob/main/release_notes/6.0.0.md) — Major release of the BDD test framework. (not read: fetch limit)

### Elsewhere in the ecosystem

- [docfind: fast client-side docs search](https://code.visualstudio.com/blogs/2026/01/15/docfind) — Rust engine compiled to WASM: RAKE keywords in a finite state transducer pointing to scored documents, FSST-compressed text; ~5.9 MB raw (~2.7 MB Brotli) for ~3,700 docs, ~0.4 ms per query.
- [docfind](https://github.com/microsoft/docfind) — The open-source engine. (not read: fetch limit)
- [docfind live demo](https://microsoft.github.io/docfind/) — Searching an index of 50,000 news articles. (not read: fetch limit)
- [Web Almanac 2025](https://almanac.httparchive.org/en/2025/) — HTTP Archive's annual state-of-the-web report. (not read: fetch limit)
- [Web Almanac 2025: WebAssembly](https://almanac.httparchive.org/en/2025/webassembly) — WASM usage chapter. (not read: fetch limit)
- [Web Almanac 2025: Performance](https://almanac.httparchive.org/en/2025/performance) — Performance chapter. (not read: fetch limit)
- [Web Almanac 2025: Page weight](https://almanac.httparchive.org/en/2025/page-weight) — Page weight keeps growing. (not read: fetch limit)
- [Microsoft will discontinue Windows (prediction)](https://gamesbymason.com/blog/2026/microsoft/) — Predicts a Windows-themed Linux distribution replacing Windows. (not read: fetch limit)
- [Reasons to stop using MySQL](https://optimizedbyotto.com/post/reasons-to-stop-using-mysql/) — Argues MySQL under Oracle is open source in licence only (closed development, ignored contributions), declining technically with regressions and few features, and opaque on CVEs; recommends MariaDB.
- [The state of WebAssembly 2025 and 2026](https://platform.uno/blog/the-state-of-webassembly-2025-2026/) — Overview of WASM progress and what is next. (not read: fetch limit)

## Packages and tools

- [jquery](https://www.npmjs.com/package/jquery) — 4.0: ES modules, IE 10 and older dropped. · area: frontend-ui
- [astro](https://www.npmjs.com/package/astro) — Content-first framework; v6 beta out, team now at Cloudflare. · area: web-frameworks
- [Node.js](https://github.com/nodejs/node) — 25.4.0: stable require(esm) and compile cache, global proxy from env. · area: runtime
- [devalue](https://www.npmjs.com/package/devalue) — Serializer patched for DoS on untrusted input. · area: security
- [@sveltejs/kit](https://www.npmjs.com/package/@sveltejs/kit) — Patched for prerendering DoS and SSRF. · area: web-frameworks
- [electron](https://www.npmjs.com/package/electron) — 40.0: Chromium 144, V8 14.4, Node 24.11.1. · area: frontend-ui
- [Deno](https://github.com/denoland/deno) — 2.6.5 patch release. · area: runtime
- [Aspire](https://github.com/dotnet/aspire) — Distributed app orchestration, now first-class for JavaScript. · area: devops-infra
- [@wooorm/starry-night](https://www.npmjs.com/package/@wooorm/starry-night) — GitHub-like syntax highlighting. · area: frontend-ui
- [extension](https://www.npmjs.com/package/extension) — Extension.js 3 cross-browser extension CLI. · area: build-tooling
- [react-aria-components](https://www.npmjs.com/package/react-aria-components) — Adobe's accessible React components. · area: frontend-ui
- [localspace](https://www.npmjs.com/package/localspace) — localForage-compatible browser storage toolkit. · area: utilities
- [p5](https://www.npmjs.com/package/p5) — 2.2 with WebGPU mode. · area: frontend-ui
- [mediabunny](https://www.npmjs.com/package/mediabunny) — 1.29: MPEG-TS support. · area: utilities
- [prettier](https://www.npmjs.com/package/prettier) — 3.8: Angular 21.1 support. · area: build-tooling
- [@logtape/logtape](https://www.npmjs.com/package/@logtape/logtape) — 2.0 logging library for Node, Deno, Bun and browsers. · area: observability
- [vue-tel-input](https://www.npmjs.com/package/vue-tel-input) — Vue phone input. · area: frontend-ui
- [d3-3d](https://www.npmjs.com/package/d3-3d) — 3D projections for D3. · area: frontend-ui
- [convert](https://www.npmjs.com/package/convert) — Type-safe unit conversions. · area: utilities
- [@donedeal0/superdiff](https://www.npmjs.com/package/@donedeal0/superdiff) — Object and array diffs. · area: utilities
- [jasmine](https://www.npmjs.com/package/jasmine) — 6.0 BDD test framework. · area: testing
- [docfind](https://github.com/microsoft/docfind) — Rust/WASM client-side search engine. · area: utilities

## Worth learning next

- Test `require(esm)` in a CommonJS Node service to drop dynamic-import workarounds before moving to Node 26 LTS.
- Audit any use of devalue or custom deserialisers of untrusted input for resource-exhaustion DoS.
- MySQL vs MariaDB vs Postgres for new backend projects, given the governance concerns.

## Source

- Issue on the web: https://javascriptweekly.com/issues/769
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdcc955e7ad762)
