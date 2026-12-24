---
title: "JavaScript Weekly #797: Reimplementing htmx from scratch"
source: "JavaScript Weekly"
date: 2026-08-04
topic: nodejs
tags: [javascript-weekly, npm, supply-chain-security, htmx, nextjs, typescript]
link: "https://javascriptweekly.com/issues/797"
gmail_thread: "19fcdd692b31610f"
---

## Summary

Issue #797 leads with Next.js 16.3 (faster builds, optional TypeScript 7 type checking, faster SSR, Instant Navigations) and a from-scratch htmx rebuild, but the most urgent item is a live npm supply-chain incident: the keyv and cacheable packages were hijacked by a credential-stealing worm that has spread to hundreds of packages. Alongside sit a guide to releasing npm packages securely (staged and trusted publishing) and GitHub's new publish-time malware scanning. Articles cover SPA memory-leak soak tests, lossy JSON round-trips, cdnjs's move to Workers and R2, and adding Go's defer to the TypeScript compiler; releases include Node.js 26.6.0 and 24.19.0 LTS, MobX 7, Vite 8.2 and Hono 4.13.

## Key takeaways

- Check lockfiles for keyv, cacheable and the other packages in Wiz's IOC list; Node backends commonly pull keyv in transitively through caching libraries, so this incident can reach server code, not just frontends.
- Publish your own packages with trusted publishing (OIDC from CI, no long-lived npm tokens) and staged publishing; GitHub now malware-scans every npm package at publish time, which adds a delay before a new version can be installed.
- JSON.parse/JSON.stringify is lossy: BigInt throws, large integers lose precision, undefined disappears, Date becomes a string; make conversion boundaries explicit with schemas or revivers.
- Catch SPA memory leaks in CI with a Playwright soak test that loops one user flow in the same browser context and fails if DOM node or listener counts keep growing.
- Prefer TypeScript's existing `using` declarations for cleanup over forking the compiler to add a Go-style defer.
- Sean Goedecke argues the most important prompting skill is expertise in the domain you prompt about.

## Links

### Top stories

- [Next.js 16.3 released](https://nextjs.org/blog/next-16-3) — Release post: faster builds, optional TypeScript 7 type checking, faster SSR, Instant Navigations and AI improvements from the expanded team. (not read: fetch limit)
- [Next.js 16.3: Instant Navigations](https://nextjs.org/blog/next-16-3-instant-navigations) — Companion post on SPA-like navigation for Server Components. (not read: fetch limit)
- [Next.js 16.3: AI improvements](https://nextjs.org/blog/next-16-3-ai-improvements) — Companion post on the release's AI-facing changes. (not read: fetch limit)
- [Dan Abramov joins Next.js](https://bsky.app/profile/danabra.mov/post/3mp5b3nd3ws2k) — Bluesky post on joining the Next.js team. (not read: failed)
- [Pete Hunt joins Next.js](https://x.com/rauchg/status/2077870043833229692) — Post announcing Pete Hunt's move to the team. (not read: failed)
- [Let's make the worst htmx ever](https://zserge.com/posts/worst-htmx-ever/) — Serge Zaitsev rebuilds the core of htmx in minimal code to show what it does under the hood, following his "worst" React and Vue rebuilds. (not read: fetch limit)
- [The worst React ever](https://zserge.com/posts/worst-react-ever/) — Earlier post in the series rebuilding React's essence. (not read: fetch limit)
- [The worst Vue.js ever](https://zserge.com/posts/worst-vuejs-ever/) — Earlier post rebuilding Vue's reactivity core. (not read: fetch limit)
- [The secure way to release an npm package in 2026](https://evilmartians.com/chronicles/the-secure-way-to-release-an-npm-package) — Andrey Sitnik (PostCSS author) on staged and trusted publishing and why each step protects users. (not read: fetch limit)
- [Disrupting supply chain attacks on npm and GitHub Actions](https://github.blog/security/supply-chain-security/disrupting-supply-chain-attacks-on-npm-and-github-actions/) — GitHub's overview of its npm and Actions supply-chain hardening. (not read: fetch limit)
- [npm publish-time malware scanning and dual-use metadata](https://github.blog/changelog/2026-07-28-npm-publish-time-malware-scanning-and-dual-use-metadata/) — Changelog: every npm package is scanned for malware when published, delaying availability. (not read: fetch limit)

### In brief

- [Popular npm packages in the keyv and cacheable namespaces compromised](https://socket.dev/blog/popular-npm-packages-in-the-keyv-and-cacheable-namespaces-compromised-in-active-supply-chain) — Socket's report on the active credential-stealing worm in keyv and cacheable. (not read: fetch limit)
- [Wiz IOC list of compromised packages](https://github.com/wiz-sec-public/wiz-research-iocs/blob/main/reports/keyv-packages.csv) — Wiz's running CSV of affected packages and versions. (not read: fetch limit)
- [What's new in Astro, July 2026](https://astro.build/blog/whats-new-july-2026/) — Astro team's monthly update. (not read: fetch limit)
- [What's new in Svelte, August 2026](https://svelte.dev/blog/whats-new-in-svelte-august-2026) — Svelte monthly update, including the first SvelteKit 3 previews. (not read: fetch limit)
- [Deno vs Oracle JavaScript trademark case filing](https://ttabvue.uspto.gov/ttabvue/v?pno=92086835&pty=CAN&eno=26) — USPTO TTAB docket entry for the fifth extension Deno consented to. (not read: fetch limit)
- [TanStack has a new look](https://tanstack.com/blog/tanstack-has-a-new-look) — TanStack's rebrand post. (not read: fetch limit)
- [Introducing TanStack Markdown and Highlight](https://tanstack.com/blog/introducing-tanstack-markdown-and-highlight) — Two new TanStack libraries for Markdown rendering and syntax highlighting. (not read: fetch limit)

### Releases

- [MobX 7.0.0](https://github.com/mobxjs/mobx/releases/tag/mobx%407.0.0) — Slimmer MobX with deprecations removed and Proxy-backed observables always on. (not read: fetch limit)
- [mobx-react 10.0.0](https://github.com/mobxjs/mobx/releases/tag/mobx-react%4010.0.0) — Updated React bindings for MobX 7. (not read: fetch limit)
- [Node.js v26.6.0 (Current)](https://nodejs.org/en/blog/release/v26.6.0) — Latest Current-line release notes. (not read: fetch limit)
- [Node.js v24.19.0 (LTS)](https://nodejs.org/en/blog/release/v24.19.0) — LTS-line release notes. (not read: fetch limit)
- [Vite 8.2 changelog](https://github.com/vitejs/vite/blob/v8.2.0/packages/vite/CHANGELOG.md) — Changes in Vite 8.2. (not read: fetch limit)
- [React Three Fiber 9.7](https://github.com/pmndrs/react-three-fiber/releases/tag/v9.7.0) — Release notes. (not read: fetch limit)
- [Lerna 10.0](https://github.com/lerna/lerna/releases/tag/v10.0.0) — Monorepo tool major release. (not read: fetch limit)
- [Hono 4.13.0](https://github.com/honojs/hono/releases/tag/v4.13.0) — Release notes for the multi-runtime web framework. (not read: fetch limit)

### Articles and videos

- [Your SPA is leaking memory: soak test it](https://denodell.com/blog/your-spa-is-leaking-memory-soak-test-it) — Den Odell's Playwright soak-test recipe that watches DOM node and listener counts and fails CI on leaks. (not read: fetch limit)
- [Your JSON is lying to you](https://blog.gaborkoos.com/posts/2026-08-03-Your-JSON-Is-Lying-to-You/) — Gabor Koos on what JSON round-trips lose (big integers, undefined, Date and more) and how to make boundaries explicit. (not read: fetch limit)
- [cdnjs at 9 billion requests a day: a migration story](https://blog.cloudflare.com/cdnjs-dev-platform-migration/) — Cloudflare on moving cdnjs entirely onto Workers and R2. (not read: fetch limit)
- [Adding Go's defer to the TypeScript compiler](https://healeycodes.com/adding-defer-to-the-typescript-compiler) — Andrew Healey forks TypeScript to add defer, then concludes `using` already covers the need. (not read: fetch limit)
- [TypeScript 5.2's new keyword: using](https://www.totaltypescript.com/typescript-5-2-new-keyword-using) — Explainer on explicit resource management with `using`. (not read: fetch limit)
- [Learning Remix 3](https://malstrom.me/blog/learning-remix-3) — Mark Malstrom ports a Solid 2.0 demo to Remix 3's server-first model. (not read: fetch limit)
- [Why npm dependency trees are so big](https://nesbitt.io/2026/07/28/why-npm-dependency-trees-are-so-big.html) — Andrew Nesbitt on the causes of large npm dependency graphs. (not read: fetch limit)

### Code and tools

- [TanStack Charts comparison](https://tanstack.com/charts/latest/docs/comparison) — How the new chart grammar compares with established charting libraries. (not read: fetch limit)
- [How microdiff is so fast](https://byteofdev.com/posts/microdiff/) — Jacob Jackson's 2022 post on microdiff's performance tricks. (not read: fetch limit)
- [Virtua comparison table](https://github.com/inokawa/virtua#comparison) — Virtua versus other virtual list libraries. (not read: fetch limit)
- [Perspective window columns PR](https://github.com/perspective-dev/perspective/pull/3207) — The pull request adding window columns in Perspective 5. (not read: fetch limit)

### Elsewhere in the ecosystem

- [Hashbang comments in JavaScript](https://www.youtube.com/watch?v=o98XmRVjxWs) — Mat Marquis's short video on JavaScript's third comment type. (not read: failed)
- [ECMAScript spec: hashbang comments](https://tc39.es/ecma262/multipage/ecmascript-language-lexical-grammar.html#sec-hashbang) — The spec section defining hashbang comments. (not read: fetch limit)
- [LLMs reward expertise](https://www.seangoedecke.com/llms-reward-expertise/) — Sean Goedecke argues domain expertise is the key prompting skill. (not read: fetch limit)
- [Dynamic API projections for Node.js](https://devblogs.microsoft.com/ifdef-windows/a-new-way-to-bring-native-windows-apis-to-javascript-introducing-dynamic-api-projections-for-node-js/) — Microsoft previews calling WinRT APIs from Node and Electron without native addons. (not read: fetch limit)
- [gRPC and inbound TCP on Cloudflare Workers](https://blog.cloudflare.com/grpc-workers/) — Workers adds inbound TCP connections and gRPC in private beta. (not read: fetch limit)
- [Stacked pull requests are now in public preview](https://github.blog/changelog/2026-07-30-stacked-pull-requests-are-now-in-public-preview/) — GitHub's native stacked PRs. (not read: fetch limit)

## Packages and tools

- [next](https://www.npmjs.com/package/next) — React framework; 16.3 adds faster builds, optional TypeScript 7 checking, faster SSR and Instant Navigations · area: web-frameworks
- [htmx](https://htmx.org/) — Hypermedia library rebuilt from scratch in this issue's lead article · area: frontend-ui
- [postcss](https://www.npmjs.com/package/postcss) — CSS transformer by the author of the npm release-security guide · area: build-tooling
- [keyv](https://www.npmjs.com/package/keyv) — Key-value storage adapter compromised by a credential-stealing worm (check versions) · area: databases-orms
- [cacheable](https://www.npmjs.com/package/cacheable) — Caching library in the compromised namespace · area: utilities
- [mobx](https://www.npmjs.com/package/mobx) — State manager; 7.0 removes deprecations and always uses Proxy observables · area: frontend-ui
- [Javy](https://github.com/bytecodealliance/javy) — Compiles JavaScript to WebAssembly for WASM runtimes; 9.1 released · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool; 8.2 released · area: build-tooling
- [@react-three/fiber](https://www.npmjs.com/package/@react-three/fiber) — React renderer for Three.js; 9.7 released · area: frontend-ui
- [lerna](https://www.npmjs.com/package/lerna) — Monorepo management tool; 10.0 released · area: build-tooling
- [hono](https://www.npmjs.com/package/hono) — Small multi-runtime web framework; 4.13.0 released · area: web-frameworks
- [Playwright](https://playwright.dev/) — Browser automation used for memory soak tests · area: testing
- [cdnjs](https://cdnjs.com/) — Free JavaScript library CDN now running on Workers and R2 · area: devops-infra
- [TanStack Charts](https://tanstack.com/charts/latest) — New framework-neutral chart grammar rendering to SVG or canvas · area: frontend-ui
- [microdiff](https://github.com/AsyncBanana/microdiff) — Fast object and array diffing; 1.6 adds Temporal type support · area: utilities
- [virtua](https://github.com/inokawa/virtua) — Small virtual list and grid for React, Vue, Solid, Svelte and Angular · area: frontend-ui
- [Perspective](https://perspective-dev.github.io/) — WASM data visualization component for large or streaming datasets; 5.0/5.1 add wasm64 and window columns · area: frontend-ui
- [Neutralinojs](https://github.com/neutralinojs/neutralinojs/releases/tag/v6.9.0) — Lightweight Electron alternative; 6.9 adds a C++ network API free of webview CORS · area: frontend-ui
- [DukPy](https://github.com/amol-/dukpy/releases/tag/0.6.0) — JavaScript interpreter for Python; 0.6 moves to QuickJS-NG · area: runtime
- [isomorphic-git](https://github.com/isomorphic-git/isomorphic-git) — Pure JavaScript Git for Node and browsers; 1.40.0 released · area: utilities
- [better-result](https://github.com/dmmulroy/better-result) — Lightweight TypeScript Result type with generator-based composition; 3.0 released · area: utilities
- [ip-address](https://github.com/beaugunderson/ip-address) — Parse, validate and manipulate IPv4 and IPv6 addresses; 10.4 released · area: http-networking

## Worth learning next

- Set up npm trusted publishing from GitHub Actions for any package you maintain, and add a lockfile check against published IOC lists to CI.
- Explicit serialisation at API boundaries in Node.js (BigInt, dates, undefined) with a schema library.
- TypeScript `using` and `Symbol.asyncDispose` for cleaning up DB connections and file handles.

## Source

- Issue on the web: https://javascriptweekly.com/issues/797
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fcdd692b31610f)
