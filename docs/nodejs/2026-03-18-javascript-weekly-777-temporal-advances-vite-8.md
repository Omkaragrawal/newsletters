---
title: "JavaScript Weekly #777: It’s about time: Temporal advances, Vite accelerates"
source: "JavaScript Weekly"
date: 2026-03-18
topic: nodejs
tags: [javascript, temporal, tc39, vite, build-tools, source-maps]
link: "https://javascriptweekly.com/issues/777"
gmail_thread: "19cfd1abb1ea5ae6"
---

## Summary

Issue #777 leads with Bloomberg's history of the Temporal date/time API, now at Stage 4, and the Vite 8 release, where Rolldown replaces Rollup and esbuild. It also covers the TC39 meeting round-up, VoidZero open-sourcing Vite+, Electron 41, Nitro v3 beta and Vitest 4.1, a look at how source maps became the ECMA-426 standard, a 130k-line React-to-Svelte rewrite done with coding agents, a study of frontend memory leaks, Matteo Collina on why Node.js needs a virtual file system, and S3's new account regional namespaces against bucketsquatting.

## Key takeaways

- Temporal (proposed in 2017 by a Moment.js maintainer) reached Stage 4 at the March TC39 meeting, alongside Import Text, Error Stack Accessor and Iterator Includes; Safari and Node.js are the remaining gaps.
- Vite 8: Rolldown replaces both Rollup and esbuild, `@vitejs/plugin-react` v6 drops Babel, and it adds Wasm SSR and browser console forwarding to the terminal. VoidZero's Vite+ (Vite, Vitest, Oxlint, Oxfmt, Rolldown, tsdown in one toolchain) is now open source in alpha.
- Coding agents can make framework switching easier rather than locking teams into the most popular frameworks: one team rewrote 130k lines from React to Svelte in two weeks.
- In a study of 500 React, Vue and Angular apps, missing timer cleanups and un-removed event listeners caused most memory leaks; the same discipline applies to long-lived Node.js processes.
- Amazon S3 account regional namespaces stop "bucketsquatting", where attackers register a bucket name your code or docs expect.

## Links

### Top stories

- [Temporal: the 9-year journey to fix time in JavaScript](https://bloomberg.github.io/js-blog/post/temporal/) — Jason Williams (Bloomberg) on why Date was broken, how Temporal was proposed in 2017 and where support stands. (not read: fetch limit)
- [MDN: Temporal background and concepts](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal#background_and_concepts) — MDN's explanation of why JavaScript date handling is messy and how Temporal's types fix it. (not read: fetch limit)
- [Temporal proposal docs](https://tc39.es/proposal-temporal/docs/) — The proposal's documentation and cookbook. (not read: fetch limit)
- [Can I use: Temporal](https://caniuse.com/temporal) — Browser support table for Temporal. (not read: fetch limit)
- [Announcing Vite 8](https://vite.dev/blog/announcing-vite8) — The release post: Rolldown-based builds, React plugin without Babel, Wasm SSR and console forwarding. (not read: fetch limit)
- [Rolldown](https://rolldown.rs/) — The Rust bundler now under Vite. (not read: fetch limit)
- [Announcing Vite+ alpha](https://voidzero.dev/posts/announcing-vite-plus-alpha) — VoidZero open-sources its unified toolchain, originally planned as a commercial product. (not read: fetch limit)

### In brief

- [TC39 advances Temporal to Stage 4](https://socket.dev/blog/tc39-advances-temporal-to-stage-4) — Sarah Gooding's round-up of the March TC39 meeting and the proposals that moved. (not read: fetch limit)
- [Import Text proposal](https://github.com/tc39/proposal-import-text) — Importing a file's contents as a string. (not read: fetch limit)
- [Error Stack Accessor proposal](https://github.com/tc39/proposal-error-stack-accessor) — Standardising the `stack` property on errors. (not read: fetch limit)
- [Iterator Includes proposal](https://github.com/tc39/proposal-iterator-includes) — An `includes` method for iterators. (not read: fetch limit)
- [BigInt constants proposal](https://github.com/qntm/proposal-bigint-constants) — qntm's joke proposal for constants like `BigInt.PI = 3`. (not read: fetch limit)
- [State of Vue and Vite 2026: Vue.js Amsterdam recap](https://laurentcazanove.com/blog/state-of-vue-vite-2026-amsterdam-recap) — Announcements from the conference, including Vue Router 5, Vite 8 and Void Cloud. (not read: fetch limit)

### Releases

- [Electron 41.0](https://www.electronjs.org/blog/electron-41-0) — ASAR integrity digest, MSIX auto-updating, better Wayland support; Chromium 146, Node 24.14.0, V8 14.6. (not read: fetch limit)
- [Nitro v3 beta](https://nitro.build/blog/v3-beta) — Adds a production server to a Vite app on any runtime. (not read: fetch limit)
- [Vitest 4.1](https://vitest.dev/blog/vitest-4-1.html) — Test runner release supporting Vite 8. (not read: fetch limit)
- [Preact 10.29.0](https://github.com/preactjs/preact/releases/tag/10.29.0) — Release notes. (not read: fetch limit)
- [Prisma 7.5.0](https://github.com/prisma/prisma/releases/tag/7.5.0) — Release notes. (not read: fetch limit)
- [Babel 8.0 RC3](https://github.com/babel/babel/releases/tag/v8.0.0-rc.3) — Third release candidate of Babel 8. (not read: fetch limit)
- [Vue 3.6.0 beta 8](https://github.com/vuejs/core/blob/minor/CHANGELOG.md#360-beta8-2026-03-16) — Changelog entry. (not read: fetch limit)

### Articles and videos

- [Source maps: shipping features through standards](https://bloomberg.github.io/js-blog/post/standardizing-source-maps/) — Jon Kuperman on how source maps went from convention to the ECMA-426 standard. (not read: fetch limit)
- [ECMA-426 source map specification](https://tc39.es/ecma426/) — The standard itself. (not read: fetch limit)
- [How we rewrote 130k lines from React to Svelte in two weeks](https://strawberrybrowser.com/blog/react-to-svelte) — Strawberry on using coding agents for a full framework migration. (not read: fetch limit)
- [Best practices for Svelte developers](https://svelte.dev/docs/svelte/best-practices) — New Svelte docs page on writing robust apps. (not read: fetch limit)
- [An empirical study of frontend memory leaks](https://stackinsight.dev/blog/memory-leak-empirical-study/) — Analysis of 500 apps finding timer and event-listener cleanup misses behind most leaks. (not read: fetch limit)
- [Rewriting a 12-year-old JavaScript library in TypeScript](https://ifandelse.com/blog/rewriting-a-12-year-old-javascript-library-in-typescript/) — Jim Cowart on porting the Machina state machine library. (not read: fetch limit)
- [Lies I was told about collaborative editing: why we don't use Yjs](https://www.moment.dev/blog/lies-i-was-told-pt-2) — Alex Clemmer on the team's reasons for not using Yjs. (not read: fetch limit)
- [Breaking and securing OAuth 2.0 in frontends](https://www.youtube.com/watch?v=oGktdQ45bTg) — Philippe De Ryck's talk on OAuth attacks and defences in browser apps. (not read: failed)
- [How I added Bluesky likes to my Astro blog](https://loige.co/how-i-added-bluesky-likes-to-my-astro-blog/) — Luciano Mammino's walkthrough. (not read: fetch limit)
- [Why Node.js needs a virtual file system](https://blog.platformatic.dev/why-nodejs-needs-a-virtual-file-system) — Matteo Collina makes the case for a VFS in Node.js core. (not read: fetch limit)
- [Native JSON modules are finally real](https://allthingssmitty.com/2026/03/16/native-json-modules-are-finally-real/) — Matt Smith on importing JSON with import attributes. (not read: fetch limit)

### Code and tools

- [Nuxt 4.4](https://nuxt.com/blog/v4-4) — Vue Router v5, custom `useFetch`/`useAsyncData` factories, typed layout props and build profiling. (not read: fetch limit)
- [reveal.js 6.0 release](https://github.com/hakimel/reveal.js/releases/tag/6.0.0) — Breaking changes, a move to Vite and an official React wrapper. (not read: fetch limit)
- [RedwoodSDK 1.0](https://rwsdk.com/blog/redwood-v1-getting-out-of-the-weeds) — Server-first React framework as a Vite plugin built around Cloudflare Workers, D1, Durable Objects and R2. (not read: fetch limit)
- [Why RedwoodSDK chose Cloudflare](https://rwsdk.com/blog/why-cloudflare-unified-platform) — The reasoning behind the single-platform bet. (not read: fetch limit)

### Elsewhere

- [The 49MB web page](https://thatshubham.com/blog/news-audit) — Loading one NY Times page made 422 requests and moved 49 MB; reflections on why news sites got so heavy. (not read: fetch limit)
- [VS Code 1.111](https://code.visualstudio.com/updates/v1_111) — First release on VS Code's new weekly stable cadence. (not read: fetch limit)
- [Account regional namespaces for S3 general purpose buckets](https://aws.amazon.com/blogs/aws/introducing-account-regional-namespaces-for-amazon-s3-general-purpose-buckets/) — AWS feature that scopes bucket names to an account and region. (not read: fetch limit)
- [Bucketsquatting is finally dead](https://onecloudplease.com/blog/bucketsquatting-is-finally-dead) — Why the new namespaces close the bucket-name takeover attack. (not read: fetch limit)
- [Twenty years of Amazon S3](https://aws.amazon.com/blogs/aws/twenty-years-of-amazon-s3-and-building-whats-next/) — Sébastien Stormacq on S3 turning 20. (not read: fetch limit)

## Packages and tools

- [vite](https://www.npmjs.com/package/vite) — Build tool; v8 uses Rolldown for dev and build · area: build-tooling
- [rolldown](https://www.npmjs.com/package/rolldown) — Rust bundler with Rollup-compatible plugins · area: build-tooling
- [@vitejs/plugin-react](https://www.npmjs.com/package/@vitejs/plugin-react) — v6 no longer needs Babel · area: build-tooling
- [Vite+](https://github.com/voidzero-dev/vite-plus) — Unified toolchain bundling Vite, Vitest, Oxlint, Oxfmt, Rolldown and tsdown; alpha · area: build-tooling
- [vitest](https://www.npmjs.com/package/vitest) — Test framework; 4.1 supports Vite 8 · area: testing
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; 41.0 on Chromium 146 and Node 24.14 · area: runtime
- [nitro](https://www.npmjs.com/package/nitro) — Server toolkit for any runtime; v3 beta plugs into Vite · area: web-frameworks
- [nuxt](https://www.npmjs.com/package/nuxt) — Full-stack Vue framework; 4.4 · area: web-frameworks
- [rwsdk](https://www.npmjs.com/package/rwsdk) — RedwoodSDK 1.0, Cloudflare-native React framework · area: web-frameworks
- [reveal.js](https://www.npmjs.com/package/reveal.js) — HTML presentation framework; 6.0 · area: frontend-ui
- [preact](https://www.npmjs.com/package/preact) — 10.29.0 · area: frontend-ui
- [prisma](https://www.npmjs.com/package/prisma) — ORM; 7.5.0 · area: databases-orms
- [@babel/core](https://www.npmjs.com/package/@babel/core) — Babel 8.0 RC3 · area: build-tooling
- [machina](https://www.npmjs.com/package/machina) — Finite state machine library rewritten in TypeScript · area: utilities
- [defuddle](https://github.com/kepano/defuddle) — 0.14.0, extracts a page's main content as Markdown (modern take on Readability) · area: utilities
- [Readability](https://github.com/mozilla/readability) — Mozilla's article-extraction library · area: utilities
- [Extension.js](https://extension.js.org/) — 3.9, zero-config cross-browser extension framework · area: build-tooling
- [react-native-sandbox](https://github.com/callstackincubator/react-native-sandbox) — 0.5, runs isolated React Native instances in one app · area: frontend-ui
- [xo](https://github.com/xojs/xo) — 2.0, opinionated ESLint 10 wrapper · area: build-tooling
- [poku](https://poku.io/) — 4.1, test runner for Node, Bun and Deno · area: testing
- [sax](https://github.com/isaacs/sax-js) — 1.6, streaming SAX XML parser · area: utilities
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — 17.0, client for YouTube's private API · area: http-networking
- [svelte-spa-router](https://github.com/ItalyPaleAle/svelte-spa-router) — 5.0, router for Svelte 5 SPAs · area: frontend-ui
- [pdfkit](https://github.com/foliojs/pdfkit) — 0.18, PDF generation for Node and browsers · area: utilities
- [eslint-plugin-cypress](https://github.com/cypress-io/eslint-plugin-cypress) — v6.2.0, ESLint rules for Cypress tests · area: testing
- [Difftastic](https://difftastic.wilfred.me.uk/) — Syntax-aware diff tool supporting JS and TS · area: cli-terminal

## Worth learning next

- Temporal for Node.js backends: storing `Instant`s, converting to `ZonedDateTime` at the edges, and polyfills until Node ships it.
- Memory-leak hygiene in long-running Node services: clearing timers and listeners, heap snapshots.
- Rolldown-based builds for Node.js libraries (tsdown) versus tsc plus esbuild.

## Source

- Issue on the web: https://javascriptweekly.com/issues/777
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfd1abb1ea5ae6)
