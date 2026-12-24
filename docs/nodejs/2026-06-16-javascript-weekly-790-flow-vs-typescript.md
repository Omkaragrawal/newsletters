---
title: "Flow vs TypeScript in 2026"
source: "JavaScript Weekly"
date: 2026-06-16
topic: nodejs
tags: [javascript, typescript, npm, supply-chain-security, eslint, testing]
link: "https://javascriptweekly.com/issues/790"
gmail_thread: "19ed1bf9fbdd6be0"
---

## Summary

JavaScript Weekly #790 leads with Meta's comparison of Flow and TypeScript in 2026 and GitHub's notice that npm v12 will stop running install scripts by default. It also has Carson Gross on cheap code versus expensive understanding, how TanStack cut type-checking work by up to 86% in Table v9, making a TypeScript NumPy port as fast as native, and a warning about fake recruiters sending backdoored coding tests. Releases include Playwright 1.61, ESLint 10.5, TanStack AI beta, eslint-plugin-unicorn 67, zod-compiler, billboard.js 4.0, Biome 2.5, axios 1.18 and WASI 0.3.

## Key takeaways

- npm v12 will not run `preinstall`/`install`/`postinstall` scripts unless you explicitly allow them; upgrade to npm 11.16.0 now to see warnings for every script v12 would block, and allow-list the few native builds you need. This closes a common supply-chain path.
- Flow's syntax now tracks TypeScript closely, but its stricter defaults reject several crash-prone patterns TypeScript's strict mode accepts, and it adds features like exhaustive `match` expressions.
- TanStack used `tsc` diagnostics to find generic types causing editor lag and cut type-checking work by 62-86%; worth copying if you publish type-heavy libraries.
- zod-compiler rewrites existing Zod schemas at build time (Vite, webpack) into tree-shakeable validators, claiming 2-75x faster validation with no source changes, which matters for hot API validation paths.
- Fake recruiters on LinkedIn are sending JavaScript "coding tests" that backdoor the machine; run take-home code in a container or VM.
- WASI 0.3 adds native async to WebAssembly Components.

## Links

### Top stories

- [Flow for TypeScript users in 2026](https://medium.com/flow-type/flow-for-typescript-users-in-2026-ad07ac0a2d92) — George Zahariev (Meta) maps where Flow and TypeScript now differ in defaults and features. (not read: fetch limit)
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — GitHub's changelog on disabling lifecycle install scripts by default. (not read: fetch limit)
- [npm 11.16.0 release](https://github.com/npm/cli/releases/tag/v11.16.0) — The release that warns about scripts v12 would block. (not read: fetch limit)
- [Code is cheap(er)](https://htmx.org/essays/code-is-cheap/) — Carson Gross argues understanding stays expensive and complexity remains the main enemy. (not read: fetch limit)

### In brief

- [setup-pnpm-with-runtime GitHub Action](https://github.com/marketplace/actions/setup-pnpm-with-runtime) — pnpm team's action to install pnpm plus Node, Deno or Bun. (not read: fetch limit)
- [Compilecat](https://isaac-mason.github.io/compilecat/) — Experimental JS performance compiler doing Closure-style optimisations ([repo](https://github.com/isaac-mason/compilecat)). (not read: fetch limit)
- [SvelteKit 3.0 next.4](https://github.com/sveltejs/kit/releases/tag/%40sveltejs%2Fkit%403.0.0-next.4), [Vue 3.6 beta](https://github.com/vuejs/core/blob/minor/CHANGELOG.md#360-beta15-2026-06-11), [Vite 8.1 beta](https://github.com/vitejs/vite/blob/v8.1.0-beta.0/packages/vite/CHANGELOG.md#810-beta0-2026-06-15) and [Astro 7.0 beta](https://github.com/withastro/astro/releases/tag/astro@7.0.0-beta.4) — Major projects in pre-release. (not read: fetch limit)
- [Playwright 1.61 release notes](https://playwright.dev/docs/release-notes#version-161) — Passkey testing and a new [WebStorage API](https://playwright.dev/docs/api/class-webstorage) for local/session storage. (not read: fetch limit)
- [ESLint v10.5.0](https://eslint.org/blog/2026/06/eslint-v10.5.0-released/) — Five core rules now report narrower ranges so they don't hide other problems. (not read: fetch limit)
- [TanStack AI beta](https://tanstack.com/blog/tanstack-ai-beta) — Framework- and provider-agnostic AI toolkit. (not read: fetch limit)

### Articles and videos

- [How TanStack cut TypeScript type-checking work by up to 86%](https://tanstack.com/blog/tanstack-table-v9-typescript-performance) — Using tsc diagnostics to fix generic-type editor lag in Table v9 ([v9 beta](https://tanstack.com/blog/tanstack-table-v9-taking-form)). (not read: fetch limit)
- [React libraries and tools for 2026](https://www.robinwieruch.de/react-libraries/) — Robin Wieruch's yearly opinionated React ecosystem list. (not read: fetch limit)
- [Changing the Kindle's homepage by editing Hermes bytecode](https://sighery.com/posts/patching-kindle-homepage/) — Patching the Hermes bytecode behind the Kindle UI. (not read: fetch limit)
- [Making numpy-ts as fast as native](https://nico.codes/notes/numpyts-optimization/) — Going from 15x slower to native speed by changing who owns the bytes between JS and WASM ([numpy-ts](https://numpyts.dev)). (not read: fetch limit)
- [How building an HTML-first site doubled our users overnight](https://mohkohn.co.uk/writing/html-first/) — Replacing React with Astro. (not read: fetch limit)
- [Building a real blog easily in Astro](https://zellwk.com/blog/real-astro-blog-made-easy/) — Excerpts, update dates and other non-demo features. (not read: fetch limit)
- [Streaming HTML with textStream() in Chrome Canary](https://olliewilliams.xyz/blog/streaming-html/) — Ollie Williams on the new streaming HTML API. (not read: fetch limit)

### Elsewhere

- [Discover MapKit JS 6](https://webkit.org/blog/18027/discover-mapkit-js-6-rebuilt-for-todays-web-developer/) — Apple Maps for the web, rebuilt ([demo](https://webkit.org/demos/yosemite/)). (not read: fetch limit)
- [LinkedIn backdoor via a fake coding test](https://roman.pt/posts/linkedin-backdoor/) — A developer's account of a malicious take-home from a fake recruiter. (not read: fetch limit)
- [WASI 0.3 launched](https://bytecodealliance.org/articles/WASI-0.3) — Native async for WebAssembly Components. (not read: fetch limit)
- [performative-ui](https://vorpus.github.io/performativeUI/) — Tongue-in-cheek "AI startup" React components. (not read: fetch limit)
- [yes-we-scan](https://yes-we-scan.app/details) — Running an old USB scanner through a WASM emulator bridged with WebUSB ([printer version](https://printervention.app/details)). (not read: fetch limit)

## Packages and tools

- [flow-bin](https://www.npmjs.com/package/flow-bin) — Meta's Flow type checker for JavaScript. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — 11.16.0 warns about install scripts; v12 will block them by default. · area: build-tooling
- [htmx](https://www.npmjs.com/package/htmx.org) — HTML-driven interactivity library. · area: frontend-ui
- [compilecat](https://github.com/isaac-mason/compilecat) — Experimental JS performance compiler. · area: build-tooling
- [@playwright/test](https://www.npmjs.com/package/@playwright/test) — 1.61 adds passkey testing and a WebStorage API. · area: testing
- [eslint](https://www.npmjs.com/package/eslint) — 10.5.0 narrows reported ranges for five core rules. · area: build-tooling
- [@tanstack/ai](https://tanstack.com/blog/tanstack-ai-beta) — TanStack AI beta, provider-agnostic AI toolkit. · area: ai-llm
- [@tanstack/react-table](https://www.npmjs.com/package/@tanstack/react-table) — Table v9 beta with modular features and faster types. · area: frontend-ui
- [hermes](https://github.com/facebook/hermes) — Meta's JS engine for React Native and the Kindle UI. · area: runtime
- [numpy-ts](https://numpyts.dev) — TypeScript NumPy port tuned to native speed. · area: utilities
- [eslint-plugin-unicorn](https://www.npmjs.com/package/eslint-plugin-unicorn) — 67.0, 200+ rules including comment content, max nested calls, prefer Temporal and prefer HTTPS. · area: build-tooling
- [zod-compiler](https://github.com/gajus/zod-compiler) — Compiles Zod schemas to fast tree-shakeable validators at build time. · area: data-validation
- [billboard.js](https://www.npmjs.com/package/billboard.js) — 4.0 adds opt-in canvas rendering and smaller bundles. · area: frontend-ui
- [polycss](https://polycss.com/) — CSS-only 3D mesh rendering in the DOM. · area: frontend-ui
- [tabulator-tables](https://www.npmjs.com/package/tabulator-tables) — 6.5, interactive tables from HTML, arrays or JSON. · area: frontend-ui
- [@github/relative-time-element](https://github.com/github/relative-time-element) — 5.2.0 web component for auto-updating relative timestamps. · area: frontend-ui
- [Fable](https://github.com/fable-compiler/Fable/releases/tag/5.2.0) — 5.2, F# to JS/TS compiler now also targeting Erlang. · area: build-tooling
- [react-native](https://reactnative.dev/blog/2026/06/11/react-native-0.86) — 0.86 with Android 15+ edge-to-edge and DevTools updates. · area: frontend-ui
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — 2.5, formatter and linter now past 500 rules. · area: build-tooling
- [get-value](https://www.npmjs.com/package/get-value) — 4.1, read nested values by `a.b.c` path. · area: utilities
- [axios](https://github.com/axios/axios/releases/tag/v1.18.0) — 1.18.0 of the promise-based HTTP client. · area: http-networking
- [visx](https://visx.airbnb.tech/) — 4.0 of Airbnb's React visualisation primitives. · area: frontend-ui

## Worth learning next

- Try `npm install` with npm 11.16.0 on your services and list which dependencies rely on install scripts before v12 lands.
- Benchmark zod-compiler on a heavy request-validation schema in a Node.js API.

## Source

- Issue on the web: https://javascriptweekly.com/issues/790
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed1bf9fbdd6be0)
