---
title: "What to know about JavaScript in 2026"
source: "JavaScript Weekly"
date: 2026-04-07
topic: nodejs
tags: [javascript, supply-chain-security, npm, node-releases, tooling]
link: "https://javascriptweekly.com/issues/780"
gmail_thread: "19d68ff99ac5ac1a"
---

## Summary

JavaScript Weekly #780 leads with Google's JSIR, an open-sourced high-level intermediate representation for JavaScript proposed as an industry standard, and a 2026 overview of the JS landscape. The brief section carries the Axios npm compromise postmortem, JetStream 3 benchmarks and Cloudflare's EmDash, and releases include Node.js 25.9.0 and ESLint 10.2. Articles cover minimum-release-age as a supply-chain defense, TanStack Start, maintainer burnout and how much modern CSS now replaces JS, followed by a long tools list.

## Key takeaways

- The Axios compromise (malicious 1.14.1 and 0.30.4 live for about three hours) came from social engineering that put a RAT on the maintainer's machine and exposed npm publish credentials; the fix was downgrade, remove `plain-crypto-js`, rotate secrets, and move to OIDC publishing and immutable releases.
- A minimum release age (package cooldown) in the package manager means you don't install a version until it has been public for a while, which lets scanners and maintainers catch most short-lived malicious releases; npm-check-updates v20 also adds cooldowns.
- Node.js 25.9.0 adds `--max-heap-size`, an experimental `stream/iter` iterable streams API, AsyncLocalStorage using scopes, a single `exports` option for test-runner module mocks, and ESM code cache for single executable apps.
- JSIR: where an AST describes what code looks like, an IR describes what it does; Google already uses it for analysis and transforms, and a shared IR could underpin better linters, bundlers and refactoring tools.

## Links

- [RFC: JSIR, a high-level IR for JavaScript](https://discourse.llvm.org/t/rfc-jsir-a-high-level-ir-for-javascript/90456) — Google's proposal on the LLVM forum for a standard JS intermediate representation, with the tool open-sourced at [google/jsir](https://github.com/google/jsir). (not read: fetch limit)
- [Intermediate representation](https://en.wikipedia.org/wiki/Intermediate_representation) — Background on what an IR is in compilers. (not read: fetch limit)
- [What to know in JavaScript (2026 edition)](https://blog.master.dev/what-to-know-in-javascript-2026-edition/) — Chris Coyier's catch-up on recent ECMAScript additions, frameworks, runtimes and build tools. (not read: fetch limit)

### In brief

- [Axios npm supply chain compromise postmortem](https://github.com/axios/axios/issues/10636) — Two malicious versions published from the lead maintainer's hijacked account pulled in a dependency that dropped a cross-platform RAT; the issue lists affected versions, indicators to check and the team's move to OIDC publishing and immutable releases.
- [How the social engineering worked](https://github.com/axios/axios/issues/10636#issuecomment-4180237789) — Follow-up comment on how the attacker got onto the maintainer's machine. (not read: fetch limit)
- [Introducing the JetStream 3 benchmark suite](https://webkit.org/blog/17899/introducing-the-jetstream-3-benchmark-suite/) — WebKit, Google and Mozilla's new joint suite of JS and WebAssembly performance benchmarks. (not read: fetch limit)
- [EmDash](https://blog.cloudflare.com/emdash-wordpress/) — Cloudflare's JavaScript-based CMS pitched as a successor to WordPress. (not read: fetch limit)
- [What's new in Svelte: April 2026](https://svelte.dev/blog/whats-new-in-svelte-april-2026) — Monthly Svelte roundup. (not read: fetch limit)

### Releases

- [ESLint v10.2.0](https://eslint.org/blog/2026/04/eslint-v10.2.0-released/) — Language-aware rules via a new `meta.languages` property, plus Temporal support. (not read: fetch limit)
- [Node.js 25.9.0 (Current)](https://nodejs.org/en/blog/release/v25.9.0) — Adds `--max-heap-size`, experimental `stream/iter`, AsyncLocalStorage using scopes, TurboSHAKE and KangarooTwelve in Web Crypto, customizable REPL error handling and ESM code cache for SEA.
- [Iterable streams API docs](https://nodejs.org/docs/latest/api/stream_iter.html#iterable-streams) — Docs for the new experimental `stream/iter` module. (not read: fetch limit)

### Articles and videos

- [Minimum release age is an underrated supply chain defense](https://daniakash.com/posts/simplest-supply-chain-defense/) — Argues for setting a minimum package age in your package manager so brand-new (possibly malicious) versions aren't installed, and shows how to configure it; not a silver bullet. (not read: fetch limit)
- [TanStack Start: a client-first web framework](https://www.youtube.com/watch?v=8XGcc-FRPuo) — 30-minute talk by Tanner Linsley on TanStack Start as a full SSR framework for React and Solid. (not read: failed)
- [Burnout is real for open source maintainers](https://openjsf.org/blog/burnout-is-real-for-open-source-maintainers) — OpenJS Foundation interview and write-up with Lodash's creator on maintainer burnout. (not read: fetch limit)
- [The great CSS expansion](https://blog.gitbutler.com/the-great-css-expansion) — Reviews tasks like tooltips, dialogs and scroll animations that modern CSS now handles without JS. (not read: fetch limit)
- [Building a dual-scene fluid X-ray reveal effect in Three.js](https://tympanus.net/codrops/2026/03/23/building-a-dual-scene-fluid-x-ray-reveal-effect-in-three-js/) — Codrops tutorial on a WebGL reveal effect. (not read: fetch limit)
- [Intl can localize units, too](https://www.stefanjudis.com/today-i-learned/intl-can-localize-units-too/) — Quick tip on formatting units with `Intl.NumberFormat`. (not read: fetch limit)
- [Things learned migrating to Solid 2.0](https://www.brenelz.com/posts/migrating-to-solid-2/) — Notes from a Solid 2.0 migration. (not read: fetch limit)

### Elsewhere

- [CSS is DOOMed](https://nielsleenheer.com/articles/2026/css-is-doomed-rendering-doom-in-3d-with-css/) — Rendering 1993's Doom in 3D with pure CSS while game logic stays in JS; playable at [cssdoom.wtf](https://cssdoom.wtf/), code at [NielsLeenheer/cssDOOM](https://github.com/NielsLeenheer/cssDOOM). (not read: fetch limit)
- [CSS or BS?](https://www.keithcirkel.co.uk/css-or-bs/) — Quiz on telling real CSS properties from made-up ones. (not read: fetch limit)
- [Email address obfuscation techniques tested](https://spencermortensen.com/articles/email-obfuscation/) — Tests 25 ways of hiding email addresses from scrapers to see which still work in 2026. (not read: fetch limit)

## Packages and tools

- [JSIR](https://github.com/google/jsir) — Google's open-source high-level IR for JavaScript analysis and transformation · area: build-tooling
- [axios](https://www.npmjs.com/package/axios) — HTTP client; 1.14.1 and 0.30.4 were malicious, safe versions are 1.14.0 and 0.30.3 · area: http-networking
- [eslint](https://www.npmjs.com/package/eslint) — JS linter; v10.2.0 adds language-aware rules and Temporal support · area: build-tooling
- [Node.js](https://nodejs.org/en/blog/release/v25.9.0) — v25.9.0 adds `--max-heap-size` and experimental `stream/iter` · area: runtime
- [JetStream 3](https://webkit.org/blog/17899/introducing-the-jetstream-3-benchmark-suite/) — Browser JS and WebAssembly benchmark suite · area: testing
- [EmDash](https://blog.cloudflare.com/emdash-wordpress/) — Cloudflare's JavaScript CMS, a WordPress successor · area: web-frameworks
- [TanStack Start](https://tanstack.com/start/latest) — Client-first full-stack SSR framework for React and Solid · area: web-frameworks
- [lodash](https://www.npmjs.com/package/lodash) — Widely used JS utility library · area: utilities
- [fuse.js](https://www.npmjs.com/package/fuse.js) — Lightweight fuzzy search; v7.3 adds per-term fuzzy matching, v7.4 beta adds worker-based distributed search · area: utilities
- [Babylon.js](https://www.babylonjs.com) — Microsoft's 3D web rendering engine; v9.0 adds a node particle editor, volumetric lighting and Gaussian splatting · area: frontend-ui
- [marked](https://www.npmjs.com/package/marked) — Fast Markdown parser and compiler; v18 is mostly fixes and moves to TypeScript 6 · area: utilities
- [tinybase](https://www.npmjs.com/package/tinybase) — Reactive data store and sync engine for local-first apps; v8.1 adds Svelte 5 support · area: databases-orms
- [xdk-typescript](https://github.com/xdevplatform/xdk-typescript) — Official TypeScript SDK for the X API · area: http-networking
- [npm-check-updates](https://www.npmjs.com/package/npm-check-updates) — Upgrades package.json dependencies; v20 supports cooldowns · area: cli-terminal
- [Neutralinojs](https://github.com/neutralinojs/neutralinojs) — Lightweight cross-platform desktop app framework; 6.7 adds input simulation · area: frontend-ui
- [SVGInject](https://github.com/iconfu/svg-inject) — Inlines SVG files into the DOM at runtime for CSS styling · area: frontend-ui
- [vue-clamp](https://github.com/Justineo/vue-clamp) — Vue 3 primitives for clamping multiline text · area: frontend-ui
- [vue-virtual-scroller](https://vue-virtual-scroller.netlify.app/) — Virtual scrolling for long lists in Vue 3; v2.0 · area: frontend-ui
- [Verdaccio](https://github.com/verdaccio/verdaccio) — Self-hosted private npm registry; v6.4 · area: devops-infra
- [React Native Skia](https://github.com/Shopify/react-native-skia) — 2D graphics library for React Native; v2.6 · area: frontend-ui
- [SunEditor](https://suneditor.com/) — Vanilla JS WYSIWYG editor; v3.0 · area: frontend-ui
- [hucre](https://github.com/productdevbook/hucre) — Zero-dependency spreadsheet engine · area: utilities
- [bwip-js](https://github.com/metafloor/bwip-js) — Pure JavaScript barcode writer · area: utilities
- [QuickBEAM](https://github.com/elixir-volt/quickbeam) — JavaScript runtime on Erlang's BEAM VM with core Node API compatibility · area: runtime

## Worth learning next

- Set up a package cooldown (minimum release age) in npm/pnpm and CI for your services.
- Try Node's experimental `stream/iter` and compare it with classic streams and backpressure.
- Move npm publishing to OIDC trusted publishing for any packages you maintain.

## Source

- Issue on the web: https://javascriptweekly.com/issues/780
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d68ff99ac5ac1a)
