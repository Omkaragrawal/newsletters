---
title: "JavaScript Weekly #775: External import maps, a big Bun release, and Node.js schedule changes"
source: "JavaScript Weekly"
date: 2026-03-04
topic: nodejs
tags: [javascript-weekly, bun, nodejs-releases, import-maps, web-streams, webassembly]
link: "https://javascriptweekly.com/issues/775"
gmail_thread: "19cb5462c2ab3bec"
---

## Summary

Issue #775 leads with Bun 1.3.10 (rewritten REPL, a browser-target compile option that bundles a whole app into one HTML file, standard ES decorators, a faster event loop) and Lea Verou's trick for using external import maps today. In brief: the React Foundation formally takes over React, React Native and JSX; a preview post says Node.js will move to one major release a year with every release LTS; Deno 2.7 stabilises Temporal. The articles section argues for a WebAssembly Component Model on the web and a better JavaScript streams API, and covers Cloudflare's AI-built Next.js reimplementation, vinext. Tools include the txiki.js runtime, numpy-ts, AdonisJS v7 and the alpha of npmx.dev.

## Key takeaways

- Node.js plans to drop the odd/even split: one major release per year, and every release becomes LTS (preview post, not final yet). Expect a simpler upgrade calendar.
- Bun 1.3.10 adds `--compile --target=browser` to produce a single self-contained HTML file with all JS, CSS and assets, handy for small single-page tools.
- James Snell (Cloudflare) argues the Web Streams standard has basic usability and performance problems and shows an alternative design; worth reading for anyone moving large payloads through Node streams.
- `Error.isError()` is a safer check than `instanceof Error`, which fails across realms (iframes, VM contexts, different module copies).
- Deno 2.7 stabilises the Temporal API and adds `package.json` overrides; Temporal is close to usable for date logic across runtimes.
- Drizzle ORM's team has joined PlanetScale, and npmx.dev, a faster npm registry browser, reached alpha.

## Links

### Featured

- [Bun v1.3.10](https://bun.com/blog/bun-v1.3.10) — Rewritten REPL, browser-target single-file compile, stage 3 ES decorators, faster event loop and barrel import optimisation; summary from the issue. (not read: fetch limit)
- [TC39 decorators proposal](https://github.com/tc39/proposal-decorators) — The standard decorators spec Bun now fully supports. (not read: fetch limit)
- [External import maps, today!](https://lea.verou.me/blog/2026/external-import-maps-today/) — Lea Verou's simple but non-obvious technique to emulate external import maps until browsers support them; summary from the issue. (not read: fetch limit)
- [Web dependencies are broken](https://lea.verou.me/blog/2026/web-deps/) — Her earlier post on why using npm dependencies directly in the browser is painful. (not read: fetch limit)
- [JSPM 4.0 import map package management](https://jspm.org/jspm-4.0-release#import-map-package-management) — JSPM already ships the external import map approach. (not read: fetch limit)

### In brief

- [The React Foundation](https://react.dev/blog/2026/02/24/the-react-foundation) — New foundation owning React, React Native and JSX, with eight founding members including Meta and Seth Webster as executive director; summary from the issue. (not read: fetch limit)
- [Evolving the Node.js release schedule (preview)](https://nodejs-org-git-fork-ulisesgascon-release-announcement-openjs.vercel.app/en/blog/announcements/evolving-the-nodejs-release-schedule) — Draft announcement of one major per year, all releases LTS, no odd/even distinction; summary from the issue. (not read: fetch limit)
- [What's new in Svelte, March 2026](https://svelte.dev/blog/whats-new-in-svelte-march-2026) — Svelte's monthly roundup. (not read: fetch limit)
- [What's new in ViteLand, February 2026](https://voidzero.dev/posts/whats-new-feb-2026) — VoidZero's monthly update on Vite, Vitest, Rolldown and Oxc. (not read: fetch limit)
- [What's new in Astro, February 2026](https://astro.build/blog/whats-new-february-2026/) — Astro's monthly roundup. (not read: fetch limit)
- [Angular security advisory](https://blog.angular.dev/security-advisory-addressing-recent-vulnerabilities-in-angular-c2656249b799) — The Angular team explains two recently patched vulnerabilities. (not read: fetch limit)
- [Navigation API is Baseline Newly Available](https://web.dev/blog/baseline-navigation-api) — The Navigation API now works across all major browsers. (not read: fetch limit)

### Releases

- [Deno 2.7](https://deno.com/blog/v2.7) — Stable Temporal API, Windows on ARM support, `package.json` overrides. (not read: fetch limit)
- [Expo SDK 55](https://expo.dev/changelog/sdk-55) — New release of the React Native framework and toolchain. (not read: fetch limit)
- [Angular 21.2](https://github.com/angular/angular/releases/tag/v21.2.0) — Angular minor release. (not read: fetch limit)
- [Mediabunny 1.35](https://github.com/Vanilagy/mediabunny/releases/tag/v1.35.0) — Media toolkit release. (not read: fetch limit)
- [Neo.mjs 12.0](https://github.com/neomjs/neo/releases/tag/12.0.0) — Major release of the multi-threaded front-end framework. (not read: fetch limit)

### Articles and videos

- [Making WebAssembly a first-class language on the web](https://hacks.mozilla.org/2026/02/making-webassembly-a-first-class-language-on-the-web/) — Ryan Hunt (Mozilla) argues the Component Model could let Wasm bind straight to browser APIs and load from script tags, removing today's glue code; summary from the issue. (not read: fetch limit)
- [WebAssembly Component Model](https://component-model.bytecodealliance.org/) — Bytecode Alliance docs for the model the article builds on. (not read: fetch limit)
- [We deserve a better streams API for JavaScript](https://blog.cloudflare.com/a-better-web-streams-api/) — James M Snell proposes an alternative to Web Streams to fix usability and performance issues, as a conversation starter; summary from the issue. (not read: fetch limit)
- [The illusion of JavaScript-powered DRM](https://www.therantydev.com/javascript-drms-are-stupid) — Why copy protection written purely in JavaScript, without EME, is only friction, shown by breaking one platform's scheme; summary from the issue. (not read: fetch limit)
- [Encrypted Media Extensions](https://en.wikipedia.org/wiki/Encrypted_Media_Extensions) — Background on the browser DRM standard the DRM article contrasts with. (not read: fetch limit)
- [How Cloudflare rebuilt Next.js with AI in a week](https://blog.cloudflare.com/vinext/) — vinext, an experimental Vite-based reimplementation of the Next.js API surface so apps run in more environments; summary from the issue. (not read: fetch limit)
- [vinext: what's not supported](https://github.com/cloudflare/vinext#whats-not-supported-and-wont-be) — The trade-offs and gaps of the reimplementation. (not read: fetch limit)
- [Using Val Town to get me to the movies](https://www.raymondcamden.com/2026/03/01/using-val-town-to-get-me-to-the-movies) — Raymond Camden builds a small personal service on Val Town. (not read: fetch limit)
- [Sticky Grid Scroll](https://tympanus.net/codrops/2026/03/02/sticky-grid-scroll-building-a-scroll-driven-animated-grid/) — Tutorial on a scroll-driven animated grid ([demo](https://tympanus.net/Tutorials/StickyGridScroll/)). (not read: fetch limit)
- [From instanceof to Error.isError](https://allthingssmitty.com/2026/02/23/from-instanceof-to-error-iserror-safer-error-checking-in-javascript/) — Why `Error.isError()` is a safer error check than `instanceof`. (not read: fetch limit)
- [Proxying fetch requests in server-side JavaScript](https://humanwhocodes.com/blog/2026/03/proxying-fetch-requests-server-side-javascript/) — Nicholas C. Zakas on routing server-side `fetch` through a proxy. (not read: fetch limit)
- [Why I chose Electron over native (Syntax)](https://syntax.fm/show/983/why-i-chose-electron-over-native-and-i-d-do-it-again) — Podcast episode defending Electron for desktop apps. (not read: fetch limit)
- [React Native comes to Meta Quest](https://reactnative.dev/blog/2026/02/24/react-native-comes-to-meta-quest) — Building Meta Quest VR apps with React Native. (not read: fetch limit)

### Elsewhere in the ecosystem

- [npmx.dev alpha release](https://npmx.dev/blog/alpha-release) — Announcement of the fast npm registry browser's alpha, followed by many community posts ([accessibility culture](https://piccalil.li/blog/finding-an-accessibility-first-culture-in-npmx/), [Johnny Reilly](https://johnnyreilly.com/npmx-with-a-little-help-from-my-friends), [VoidZero](https://voidzero.dev/posts/npmx-alpha), [virtuous circle](https://roe.dev/blog/virtuous-circle), [converging communities](https://patak.cat/npmx/converging-communities.html)). (not read: fetch limit)
- [State of React Native 2025 results](https://results.stateofreactnative.com/en-US/) — Survey results from Software Mansion and Devographics. (not read: fetch limit)
- [TypeScript 5.x to 6.0 migration notes](https://gist.github.com/privatenumber/3d2e80da28f84ee30b77d53e1693378f) — Detailed migration notes the author suggests feeding to an AI agent. (not read: fetch limit)
- [Interactive xkcd 2347](https://editor.p5js.org/isohedral/full/vJa5RiZWs) — p5.js version of the [comic about single-maintainer dependencies](https://xkcd.com/2347/). (not read: fetch limit)
- [Drizzle joins PlanetScale](https://planetscale.com/blog/drizzle-joins-planetscale) — The Drizzle ORM team moves to PlanetScale. (not read: fetch limit)
- [Scrapscript: little, fun programming languages](https://taylor.town/scrapscript-000) — A list of small programming languages. (not read: fetch limit)

## Packages and tools

- [bun](https://bun.com/blog/bun-v1.3.10) — JS runtime; v1.3.10 adds new REPL, browser single-file compile, ES decorators, faster event loop · area: runtime
- [deno](https://deno.com/blog/v2.7) — JS runtime; v2.7 stabilises Temporal and adds package.json overrides · area: runtime
- [txiki.js](https://github.com/saghul/txiki.js) — Small runtime on QuickJS-ng and libuv aiming for WinterTC compliance · area: runtime
- [jspm](https://jspm.org/) — Import map package manager; 4.0 supports external import maps · area: build-tooling
- [vinext](https://github.com/cloudflare/vinext) — Experimental Vite-based reimplementation of the Next.js API · area: web-frameworks
- [@adonisjs/core](https://www.npmjs.com/package/@adonisjs/core) — AdonisJS v7, batteries-included Node.js framework (auth, ORM, queues, testing) with OpenTelemetry integration and new starter kits · area: web-frameworks
- [numpy-ts](https://www.npmjs.com/package/numpy-ts) — NumPy for TypeScript covering about 94% of its API, runs in browser, Node, Bun and Deno · area: utilities
- [@yoopta/editor](https://www.npmjs.com/package/@yoopta/editor) — Yoopta 6.0, headless Notion-style block editor for React · area: frontend-ui
- [colorthief](https://www.npmjs.com/package/colorthief) — Color Thief 3.0 extracts dominant colours from images, now with OKLCH and Web Worker support · area: frontend-ui
- [ng2-charts](https://www.npmjs.com/package/ng2-charts) — Chart.js-based charts for Angular, now Angular 20 · area: frontend-ui
- [vue-superselect](https://github.com/nemanjamalesija/vue-superselect) — Headless select and combobox for Vue 3 · area: frontend-ui
- [react-pdf](https://www.npmjs.com/package/react-pdf) — Display PDFs in React; 10.4 adds colour overrides · area: frontend-ui
- [jsnes](https://github.com/bfirsh/jsnes/releases/tag/v2.0.0) — NES emulator for browsers and Node, v2.0 · area: utilities
- [milkdown](https://github.com/Milkdown/milkdown) — Plugin-driven WYSIWYG markdown editor, 7.19 · area: frontend-ui
- [peggy](https://www.npmjs.com/package/peggy) — Simple parser generator, 5.1 · area: build-tooling
- [shiki](https://www.npmjs.com/package/shiki) — TextMate-grammar syntax highlighter, 4.0 · area: frontend-ui
- [expo](https://www.npmjs.com/package/expo) — React Native framework and toolchain, SDK 55 · area: frontend-ui
- [mediabunny](https://github.com/Vanilagy/mediabunny) — Media file toolkit for JavaScript, 1.35 · area: utilities
- [neo.mjs](https://github.com/neomjs/neo) — Multi-threaded front-end framework, 12.0 · area: frontend-ui
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM whose team joined PlanetScale · area: databases-orms
- [npmx.dev](https://npmx.dev/) — Fast browser for the npm registry, now in alpha · area: build-tooling
- [Locutus](https://locutus.io/) — TypeScript ports of standard libraries from 15 other languages · area: utilities
- [Val Town](https://www.val.town/) — Platform for writing and deploying small JavaScript services · area: devops-infra

## Worth learning next

- Read the Node.js release schedule proposal and map what "every release is LTS" means for your service upgrade cadence.
- Compare James Snell's streams proposal with Node's stream and Web Streams APIs you use for large payloads or webhooks.
- Start replacing `instanceof Error` checks with `Error.isError()` where code crosses VM or worker boundaries.

## Source

- Issue on the web: https://javascriptweekly.com/issues/775
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb5462c2ab3bec)
