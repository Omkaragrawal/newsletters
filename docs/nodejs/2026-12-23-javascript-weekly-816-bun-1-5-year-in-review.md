---
title: "JavaScript Weekly #816: Bun 1.5 compiles JavaScript to machine code"
source: "JavaScript Weekly"
date: 2026-12-23
topic: nodejs
tags: [javascript, bun, nodejs-releases, security-releases, typescript, supply-chain-security]
link: "https://javascriptweekly.com/issues/816"
gmail_thread: "1a29f06cb2d03caf"
---

## Summary

The last JavaScript Weekly of 2026 leads with Bun 1.5, which adds ahead-of-time compilation of JS/TS apps to native executables plus a built-in type checker, linter and formatter. It also flags Node.js 26.15.1, an urgent fix for a V8 `JSON.parse` memory-corruption bug, and TypeScript 7.1's content mapper API. The rest of the issue is a look back: the ten most-clicked links of 2026 and a month-by-month timeline of the year (TypeScript 7's Go compiler, npm 12 turning off install scripts, several npm worms, and Astro, VoidZero and Deno joining Cloudflare).

## Key takeaways

- If you run Node.js 26, upgrade to 26.15.1 now: a malformed JSON string passed to `JSON.parse` can corrupt V8 memory, giving a DoS or remote code execution; Node 24 and 22 use an older V8 and are not affected.
- Bun 1.5's `bun compile` produces native executables that start faster and use less memory; a warmed JIT can still win on long-running throughput, so AOT suits CLIs and short-lived processes more than long-lived servers. Anthropic reports about 40% less memory and CPU for Claude Code compiled with Bun.
- TypeScript 7.1's content mappers let packages teach `tsc` and editors to type non-TS files (TOML, YAML, CSV, Markdown imported as typed modules).
- 2026 supply-chain pattern: axios (March), TanStack via a Shai-Hulud strain (May) and keyv plus hundreds more (August) were all hit; ecosystem answers were pnpm 11 delaying new releases a day by default and npm 12 not running install scripts by default.
- Tooling consolidation: Next.js 17 will drop webpack for Turbopack only, webpack 5.114 replaces Terser with its own faster minifier, and Rollup 5 makes import attributes part of module identity.

## Links

- [Bun 1.5](https://bun.com/blog/bun-v1.5) — Release adding AOT compilation to native executables and a built-in type checker, linter and formatter. (not read: from issue text)
- [Bun 1.5 release video](https://www.youtube.com/watch?v=pDpmOVHI0ls) — Short video roundup of the release. (not read: from issue text)
- [Node.js December 2026 JSON.parse vulnerability](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability) — Security advisory: malformed JSON can corrupt memory in Node 26's V8; fixed in 26.15.1, older lines unaffected. (not read: from issue text)
- [TypeScript's content mapper API is a big deal](https://colinhacks.com/essays/typescript-content-mappers) — Zod's author explains how content mappers let packages extend `tsc` and editors to type other file formats. (not read: from issue text)
- [Announcing TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/) — The final 7.1 release that ships content mappers. (not read: from issue text)
- [Motherload](https://motherload.dev/) — Uses content mappers to import TOML, YAML, CSV and Markdown as typed modules. (not read: from issue text)

### In brief

- [Node.js Wrapped 2026](https://node-wrapped-2026.jasnell.me/) — Infographic of Node's year in commits, contributors and PRs. (not read: from issue text)
- [Are We Over Electron Yet?](https://areweoverelectronyet.com/) — Table of about 200 Electron apps and whether they are staying or moving native; most stay. (not read: from issue text)
- [OpenCode 2.6.0 changelog](https://opencode.ai/changelog/v2.6.0) — The latest app to leave Electron for a native build. (not read: from issue text)
- [e18e year in review 2026](https://e18e.dev/blog/year-in-review-2026.html) — The ecosystem-cleanup effort's look back; its benchmarks led to Nuxt fixes. (not read: from issue text)
- [replacements.fyi](https://replacements.fyi/) — e18e's dataset of lighter replacements, now over 1,000 modules. (not read: from issue text)
- [Next.js deprecating webpack support](https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack) — Next.js 17 will leave Turbopack as its only bundler early next year. (not read: from issue text)
- [Introducing Redux Waypoint](https://waypoint.reduxjs.org/blog/introducing-redux-waypoint) — A new full-stack React framework from the Redux team. (not read: from issue text)

### Releases

- [tsrs 7.1](https://oxc.rs/blog/2026-12-18-tsrs-7-1) — First stable release of the Rust port of the TypeScript compiler. (not read: from issue text)
- [Rollup 5.0](https://rollupjs.org/rollup-5-announcement/) — First major in three years; the same file imported with different attributes becomes separate module instances. (not read: from issue text)
- [webpack 5.114](https://webpack.js.org/blog/2026-12-17-webpack-5-114/) — webpack's own minifier replaces Terser and can halve minification time. (not read: from issue text)
- [Nuxt 5.0 alpha](https://github.com/nuxt/nuxt/releases/tag/v5.0.0-alpha.0) — First alpha of the next Nuxt major. (not read: from issue text)
- [pnpm 12.30](https://pnpm.io/blog/releases/12.30.0) — Point release. (not read: from issue text)
- [Vite 8.4.5](https://github.com/vitejs/vite/releases/tag/v8.4.5) — Patch release. (not read: from issue text)
- [Expo SDK 59 beta](https://expo.dev/changelog/sdk-59-beta) — Beta of the next Expo SDK. (not read: from issue text)

### Top 10 links of 2026

- [Under the hood of MDN's new frontend](https://developer.mozilla.org/en-US/blog/mdn-front-end-deep-dive/) — MDN dropped React for web components and its own server component system to avoid shipping needless JS on content pages. (not read: from issue text)
- [Axios compromised with a trojan dependency](https://www.stepsecurity.io/blog/axios-compromised-on-npm-malicious-versions-drop-remote-access-trojan) — Malicious axios versions in March pulled in a remote access trojan. (not read: from issue text)
- [Axios postmortem](https://github.com/axios/axios/issues/10636) — The axios team's write-up of the compromise. (not read: from issue text)
- [Remix 3 beta preview](https://remix.run/blog/remix-3-beta-preview) — Remix became a web-standards-first, non-React full-stack framework with its own component model. (not read: from issue text)
- [Remix 3.0 release](https://github.com/remix-run/remix/releases/tag/remix%403.0.0) — The stable 3.0 release. (not read: from issue text)
- [Framework Benchmarks](https://framework-benchmarks.as93.net/) — The same app built in many frontend frameworks, compared on bundle size, build time and memory. (not read: from issue text)
- [Functional programming jargon](https://hemanth.github.io/functional-programming-jargon/) — Plain definitions with JavaScript examples for terms like currying and monads. (not read: from issue text)
- [Web dependencies are broken; can we fix them?](https://lea.verou.me/blog/2026/web-deps/) — Lea Verou on the mess of bringing dependencies into web code. (not read: from issue text)
- [External import maps today](https://lea.verou.me/blog/2026/external-import-maps-today/) — Follow-up on using external import maps now. (not read: from issue text)
- [Nudeps](https://lea.verou.me/blog/2026/nudeps/) — Lea Verou's tool following up the same theme. (not read: from issue text)
- [tinyjs](https://tinyjs.app/) — Desktop JS apps under 10 MB using a txiki.js backend and native webview. (not read: from issue text)
- [How X is rebuilding its web app](https://blog.x.com/en/engineering/rebuilding-the-global-town-square-from-scratch) — X replaced three servers with one app on React, Vite and Fastify. (not read: from issue text)
- [JavaScript frameworks: heading into 2026](https://dev.to/this-is-learning/javascript-frameworks-heading-into-2026-2hel) — Ryan Carniato's view of the framework landscape at the start of the year. (not read: from issue text)
- [What to know in JavaScript (2026 edition)](https://frontendmasters.com/blog/what-to-know-in-javascript-2026-edition/) — Chris Coyier's catch-up on language additions, frameworks, runtimes and build tools. (not read: from issue text)
- [React Status #502](https://react.statuscode.com/issues/502) — React ecosystem's year-end roundup. (not read: from issue text)
- [Node Weekly #652](https://nodeweekly.com/issues/652) — Node ecosystem's year-end roundup. (not read: from issue text)

### JavaScript in 2026, month by month

- [jQuery 4.0](https://blog.jquery.com/2026/01/17/jquery-4-0-0/) — January: first jQuery major in years. (not read: from issue text)
- [Astro joins Cloudflare](https://blog.cloudflare.com/astro-joins-cloudflare/) — January: first of three JS acquisitions by Cloudflare. (not read: from issue text)
- [The React Foundation](https://react.dev/blog/2026/02/24/the-react-foundation) — February: React ownership moves from Meta to a foundation. (not read: from issue text)
- [ESLint 10](https://eslint.org/blog/2026/02/eslint-v10.0.0-released/) — February: ESLint major release. (not read: from issue text)
- [Oxfmt beta](https://oxc.rs/blog/2026-02-24-oxfmt-beta) — February: a much faster Prettier rival. (not read: from issue text)
- [Announcing Vite 8](https://vite.dev/blog/announcing-vite8) — March: Vite 8 release. (not read: from issue text)
- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — March: the last JS-based TypeScript major. (not read: from issue text)
- [Temporal's nine-year journey](https://bloomberg.github.io/js-blog/post/temporal/) — March: the story of getting Temporal standardised. (not read: from issue text)
- [TypeScript 7.0 beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-beta/) — April: the roughly 10x faster Go-powered compiler in beta. (not read: from issue text)
- [pnpm 11](https://pnpm.io/blog/releases/11.0) — April: new package releases wait a day before install by default. (not read: from issue text)
- [Node.js 26.0.0](https://nodejs.org/en/blog/release/v26.0.0) — May: Node 26 with Temporal on by default. (not read: from issue text)
- [Announcing Rolldown 1.0](https://voidzero.dev/posts/announcing-rolldown-1-0) — May: Rolldown reaches 1.0. (not read: from issue text)
- [TanStack npm supply-chain postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — May: a Shai-Hulud strain hits TanStack packages. (not read: from issue text)
- [2ality](https://2ality.com/) — May: Axel Rauschmayer took his blog and books offline after AI crawler load. (not read: from issue text)
- [What's new in ECMAScript 2026](https://pawelgrzybek.com/whats-new-in-ecmascript-2026/) — June: rundown of ES2026 features. (not read: from issue text)
- [VoidZero joins Cloudflare](https://voidzero.dev/posts/voidzero-cloudflare) — June: second Cloudflare acquisition. (not read: from issue text)
- [Announcing Angular v22](https://blog.angular.dev/announcing-angular-v22-c52bb83a4664) — June: Angular major. (not read: from issue text)
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — June: npm 12 to stop running install scripts by default. (not read: from issue text)
- [npm install-time security and 2FA-bypass token deprecation](https://github.blog/changelog/2026-07-08-npm-install-time-security-and-gat-bypass2fa-deprecation/) — July: npm 12 ships with install scripts off. (not read: from issue text)
- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) — July: general release of the Go compiler. (not read: from issue text)
- [Rewriting Bun in Rust](https://bun.com/blog/bun-in-rust) — July: Jarred Sumner on rewriting Bun in Rust with AI help. (not read: from issue text)
- [Bun 1.4](https://bun.com/blog/bun-v1.4) — August: first release on the Rust rewrite. (not read: from issue text)
- [npm worm compromises popular packages](https://securitylabs.datadoghq.com/articles/npm-worm-compromises-popular-npm-packages/) — August: a credential-stealing worm hits keyv and hundreds of packages. (not read: from issue text)
- [Vitest 5](https://vitest.dev/blog/vitest-5) — September: Vitest major. (not read: from issue text)
- [Announcing Vite+ 1.0](https://voidzero.dev/posts/announcing-vite-plus-1-0) — September: VoidZero's unified toolchain reaches 1.0. (not read: from issue text)
- [Fixing top-level await in Safari](https://webkit.org/blog/18227/fixing-top-level-await-in-safari/) — September: Safari 27's rewritten module loader makes TLA reliable everywhere. (not read: from issue text)
- [Deno joins Cloudflare](https://deno.com/blog/cloudflare) — October: third Cloudflare acquisition. (not read: from issue text)
- [tsrs: a Rust port of TypeScript](https://blog.cloudflare.com/typescript-rust-port/) — October: Cloudflare and VoidZero unveil tsrs. (not read: from issue text)
- [TanStack Start 1.0](https://tanstack.com/blog/tanstack-start-1-0) — October: stable release. (not read: from issue text)
- [Solid 2.0](https://github.com/solidjs/solid/releases/tag/solid-js%402.0.0) — November: Solid 2.0 goes stable. (not read: from issue text)
- [Parcel 3 alpha](https://v3.parceljs.org/blog/v3-alpha/) — November: another Rust rewrite of a bundler. (not read: from issue text)
- [State of JavaScript 2026](https://2026.stateofjs.com/en-US/) — December: survey results. (not read: from issue text)
- [WebKit features in Safari 27.3](https://webkit.org/blog/18661/webkit-features-for-safari-27-3/) — December: Temporal reaches all major browsers. (not read: from issue text)

## Packages and tools

- [bun](https://bun.com/) — JS runtime and toolkit; 1.5 adds AOT compile to native executables and built-in type checker, linter and formatter. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript compiler; 7.1 adds the content mapper API. · area: build-tooling
- [motherload](https://motherload.dev/) — Content mappers that import TOML, YAML, CSV and Markdown as typed modules. · area: build-tooling
- [tsrs](https://oxc.rs/blog/2026-12-18-tsrs-7-1) — Rust port of the TypeScript compiler; first stable release 7.1. · area: build-tooling
- [rollup](https://www.npmjs.com/package/rollup) — Bundler; 5.0 makes import attributes part of module identity. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Bundler; 5.114 ships its own minifier in place of Terser. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — React meta-framework; v17 will drop webpack for Turbopack only. · area: web-frameworks
- [nuxt](https://www.npmjs.com/package/nuxt) — Vue meta-framework; 5.0 alpha out. · area: web-frameworks
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 12.30 released. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool; 8.4.5 patch. · area: build-tooling
- [expo](https://www.npmjs.com/package/expo) — React Native framework; SDK 59 beta. · area: frontend-ui
- [axios](https://www.npmjs.com/package/axios) — HTTP client compromised on npm in March 2026. · area: http-networking
- [fastify](https://www.npmjs.com/package/fastify) — Node web framework used in X's rebuilt web app. · area: web-frameworks
- [txiki.js](https://txikijs.org/) — Small JS runtime used as tinyjs's backend. · area: runtime
- [tinyjs](https://tinyjs.app/) — Desktop apps under 10 MB with a native webview. · area: frontend-ui
- [Redux Waypoint](https://waypoint.reduxjs.org/) — New full-stack React framework built on Redux. · area: web-frameworks

## Worth learning next

- Read the Node.js JSON.parse advisory and check which services run Node 26; pin patch upgrades into your base images.
- Try `bun compile` on a small CLI or Lambda-style handler and compare cold start and memory with Node.
- Review npm 12 and pnpm 11 install-time defaults (no install scripts, release delay) and how your CI publishes packages.

## Source

- Issue on the web: https://javascriptweekly.com/issues/816
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29f06cb2d03caf)
