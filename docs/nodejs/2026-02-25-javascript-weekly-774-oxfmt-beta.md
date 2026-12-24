---
title: "JavaScript Weekly #774: Oxfmt beta: 30x faster than Prettier, 100% compatible"
source: "JavaScript Weekly"
date: 2026-02-25
topic: nodejs
tags: [javascript-weekly, code-formatting, oxc, memory, npm, xss]
link: "https://javascriptweekly.com/issues/774"
gmail_thread: "19c910486abab3b3"
---

## Summary

The lead is the beta of Oxfmt, a Rust-based formatter from VoidZero that claims full Prettier compatibility while being 30x faster than Prettier and 3x faster than Biome. For backend readers the key item is Platformatic's write-up on node-caged, a Node.js 25 Docker image with V8 pointer compression that cuts memory use by up to half. Also: npm 11.10 adds bulk trusted-publishing config and `--min-release-age`, Node.js 25.7.0 and 24.14.0 LTS ship, Firefox 148 brings `setHTML` and the Sanitizer API, and Christoph Nakazawa lists his fastest frontend toolchain.

## Key takeaways

- node-caged (Cloudflare, Igalia and the Node project) turns on V8 pointer compression for up to 50% lower memory; worth testing for memory-bound containers, keeping in mind pointer compression caps each isolate's heap (around 4 GB).
- npm 11.10 lets maintainers configure trusted publishing (OIDC from CI, no long-lived tokens) across many packages at once and adds `--min-release-age`, which can refuse brand-new versions as a supply-chain guard.
- Prefer `element.setHTML()` over `innerHTML`: it sanitises by default against XSS; Firefox 148 and Chrome 146 beta support it, Safari doesn't yet, so keep DOMPurify for now.
- Oxfmt beta adds formatting of embedded languages (JSX, YAML, HTML), Tailwind class sorting and import sorting, making it a drop-in Prettier replacement candidate for faster CI.
- Since Firefox 147, ES modules work in service workers across all major browsers.

## Links

### Top stories

- [Oxfmt beta](https://oxc.rs/blog/2026-02-24-oxfmt-beta) — Announcement of the Prettier-compatible Rust formatter, with benchmarks and new features since alpha. (not read: fetch limit)
- [Halving Node.js memory usage with pointer compression](https://blog.platformatic.dev/we-cut-nodejs-memory-in-half) — Matteo Collina explains node-caged, a Node 25 image built with V8 pointer compression, and the memory savings it gives. (not read: fetch limit)
- [Goodbye innerHTML, hello setHTML](https://hacks.mozilla.org/2026/02/goodbye-innerhtml-hello-sethtml-stronger-xss-protection-in-firefox-148/) — Mozilla on shipping the Sanitizer API in Firefox 148 for safer HTML insertion. (not read: fetch limit)
- [The fastest frontend tooling for humans and AI](https://cpojer.net/posts/fastest-frontend-tooling) — Christoph Nakazawa's preferred fast JS toolchain, also offered as Markdown for LLMs. (not read: fetch limit)

### In brief

- [Bitquine](https://aem1k.com/bitquine/) — A scrolling bitmap quine in 666 characters of HTML and JS, with an [annotated source](https://github.com/aemkei/aemkei.github.io/blob/master/bitquine/annotated.html). (not read: fetch limit)
- [Oracle's extension request in the JavaScript trademark case](https://ttabvue.uspto.gov/ttabvue/v?pno=92086835&pty=CAN&eno=22) — Oracle asked for two more months in the Deno-led cancellation case, which Deno agreed to. (not read: fetch limit)
- [JS modules in service workers everywhere](https://bsky.app/profile/patrickbrosset.com/post/3mfloileyvs27) — Patrick Brosset notes Firefox 147 completes cross-browser support. (not read: failed)
- [Compressing text with the canvas element](https://jstrieb.github.io/posts/canvas-compress/) — A trick using canvas image encoding to compress text data from JS. (not read: fetch limit)

### Releases

- [npm v11.10.0](https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/) — Bulk trusted-publishing config, script security features now GA, and `--min-release-age`. (not read: fetch limit)
- [Node.js v25.7.0 (Current)](https://nodejs.org/en/blog/release/v25.7.0) — Current line release. (not read: fetch limit)
- [Node.js v24.14.0 (LTS)](https://nodejs.org/en/blog/release/v24.14.0) — LTS line release. (not read: fetch limit)
- [ESLint 10.0.2](https://eslint.org/blog/2026/02/eslint-v10.0.2-released/) — Patch release. (not read: fetch limit)

### Articles and videos

- [My Angular Stack in 2026](https://www.youtube.com/watch?v=tT5xMfHb4Gg) — Rainer Hahnekamp's opinionated tool picks for a new Angular project. (not read: failed)
- [How to publish to npm from GitHub Actions](https://glebbahmutov.com/blog/npm-publish-from-github/) — Gleb Bahmutov sets up npm OIDC trusted publishing from a workflow. (not read: fetch limit)
- [Building an endless procedural snake with Three.js and WebGL](https://tympanus.net/codrops/2026/02/10/building-an-endless-procedural-snake-with-three-js-and-webgl/) — Codrops tutorial on procedural animation. (not read: fetch limit)
- [Isometric NYC](https://cannoneyed.com/projects/isometric-nyc) — Project write-up of an isometric New York map built on OpenSeadragon. (not read: fetch limit)

### Elsewhere

- [Windows 3.11 in the browser](https://pieter.com/) — A full retro desktop with an AltaVista recreation, a working mIRC client and games. (not read: fetch limit)
- [Git's magic files](https://nesbitt.io/2026/02/05/git-magic-files.html) — Andrew Nesbitt on `.gitignore`, `.gitmessage` and other files that change Git's behaviour. (not read: fetch limit)
- [x86 CPU emulator in CSS](https://lyra.horse/x86css/) — An x86 emulator implemented in pure CSS. (not read: fetch limit)
- [Hologram v0.7.0 porting initiative](https://hologram.page/blog/porting-initiative-delivers-hologram-v0-7-0) — Elixir web framework that compiles front-end Elixir to JavaScript. (not read: fetch limit)
- [Angular passes 100K GitHub stars](https://github.com/angular/angular) — Milestone for the Angular repo. (not read: fetch limit)

## Packages and tools

- [oxfmt](https://www.npmjs.com/package/oxfmt) — Rust-powered Prettier-compatible formatter; beta adds embedded-language formatting and import/Tailwind sorting. · area: build-tooling
- [oxlint](https://www.npmjs.com/package/oxlint) — Sister linter from the Oxc project. · area: build-tooling
- [prettier](https://www.npmjs.com/package/prettier) — The formatter Oxfmt targets for compatibility. · area: build-tooling
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — Rust formatter and linter used as a speed comparison. · area: build-tooling
- [node-caged](https://blog.platformatic.dev/we-cut-nodejs-memory-in-half) — Node.js 25 Docker image with V8 pointer compression for lower memory. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — 11.10 adds bulk trusted publishing config and `--min-release-age`. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — 10.0.2 patch release. · area: build-tooling
- [hono](https://www.npmjs.com/package/hono) — 4.12 release with faster routing. · area: web-frameworks
- [Deno](https://github.com/denoland/deno/releases/tag/v2.6.10) — 2.6.10 release. · area: runtime
- [electron](https://www.npmjs.com/package/electron) — 40.6 release. · area: frontend-ui
- [three](https://www.npmjs.com/package/three) — Three.js r183 release. · area: frontend-ui
- [vuetify](https://www.npmjs.com/package/vuetify) — 4.0, Vue UI framework, with an upgrade guide. · area: frontend-ui
- [dompurify](https://www.npmjs.com/package/dompurify) — HTML sanitiser still needed where `setHTML` isn't supported. · area: security
- [openseadragon](https://www.npmjs.com/package/openseadragon) — 6.0 adds an async, cache-managed pipeline for deep-zoom high-resolution images. · area: frontend-ui
- [bignumber.js](https://www.npmjs.com/package/bignumber.js) — 10.0, arbitrary-precision decimal arithmetic beyond Number and BigInt. · area: utilities
- [Slowmo](https://slowmo.dev/) — Library or extension that slows or pauses time (CSS animations, rAF) for debugging. · area: testing
- [react-doctor](https://github.com/millionco/react-doctor) — Scans a React codebase and gives a 0-100 health score. · area: build-tooling
- [angular-doctor](https://github.com/antonygiomarxdev/angular-doctor) — Similar health check for Angular apps. · area: build-tooling
- [vue-scrollama](https://www.npmjs.com/package/vue-scrollama) — 3.0, Vue component for scroll-driven storytelling. · area: frontend-ui
- [beautiful-mermaid](https://github.com/lukilabs/beautiful-mermaid) — 1.0, renders Mermaid diagrams to SVG or ASCII/Unicode. · area: utilities
- [plotly.js](https://www.npmjs.com/package/plotly.js) — 3.4, charts, graphs and maps. · area: frontend-ui
- [pnpm](https://www.npmjs.com/package/pnpm) — 10.30: `pnpm why` now shows a reverse dependency tree. · area: build-tooling
- [docx](https://www.npmjs.com/package/docx) — 9.6, generate and modify .docx files from JS. · area: utilities
- [tailwindcss](https://www.npmjs.com/package/tailwindcss) — 4.2 adds mauve, olive, mist and taupe palettes. · area: frontend-ui

## Worth learning next

- Try pointer compression (node-caged) on a memory-heavy Node service and measure RSS, latency and heap limits.
- Move your own npm packages to OIDC trusted publishing and evaluate `--min-release-age` for installs.

## Source

- Issue on the web: https://javascriptweekly.com/issues/774
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c910486abab3b3)
