---
title: "MDN ditches React for web components in frontend rebuild"
source: "JavaScript Weekly"
date: 2026-04-14
topic: nodejs
tags: [javascript, web-components, bun, promises, typescript, react]
link: "https://javascriptweekly.com/issues/781"
gmail_thread: "19d8d281918857c8"
---

## Summary

JavaScript Weekly #781 leads with MDN's rebuilt frontend, which drops its React single-page app for Lit web components and a home-grown server-component system. Other picks: Phaser 4.0, Bun 1.3.12 with built-in headless browser automation and an in-process cron, React security patches for a Server Components vulnerability, and articles on nested promises, halting async functions with promises that never resolve, and "parse, don't validate" in TypeScript. Tools include Ink 7, Syncpack, a Web Audio API for Node and Bun, and wa-sqlite.

## Key takeaways

- MDN's new frontend renders Lit templates to HTML in Node with Declarative Shadow DOM, includes a component's CSS only when it renders, and lazy-loads web components by tag name, so each page ships only the JavaScript it needs; with Rspack the dev server starts in about 2 seconds instead of about 2 minutes.
- You can't cancel a promise, but you can stop an async function by having it await a promise that never resolves; the function just halts and is garbage-collected. Inngest's SDK uses this to pause workflow functions before serverless timeouts, save step results and resume later while users write plain async/await.
- Bun 1.3.12 adds `Bun.WebView` (headless automation with WebKit or Chrome backends) and an in-process `Bun.cron()` that shares DB pools and caches with your app, runs on UTC and never overlaps runs.
- Patch React to 19.2.5, 19.1.6 or 19.0.5 if you use React Server Components; the releases fix a vulnerability.
- Google Search will penalise sites that hijack the back button (interfering with browser history) from June 2026.
- Swapping Jest's transformer for `@swc/jest` cut one team's frontend unit test run from 15 s to 4 s.

## Links

### Top stories

- [Under the hood of MDN's new frontend](https://developer.mozilla.org/en-US/blog/mdn-front-end-deep-dive/) — MDN replaced its React app with Lit web components plus its own server-component system: server components are Lit templates rendered in Node with Declarative Shadow DOM, CSS ships only for components that render, client components lazy-load by tag name from a flat folder, and Rspack brought dev start-up from ~2 minutes to ~2 seconds.
- [Phaser 4.0](https://phaser.io/) — The 2D WebGL and canvas game framework's 13th-birthday major release focused on performance and efficiency. (not read: fetch limit)
- [Phaser v4.0.0 release notes](https://github.com/phaserjs/phaser/releases/tag/v4.0.0) — Release page for the new major version. (not read: fetch limit)
- [Phaser skills files for AI agents](https://github.com/phaserjs/phaser/tree/master/skills) — Skill files shipped in the repo so coding agents build Phaser 4 apps correctly. (not read: fetch limit)
- [Phaser labs demos](https://labs.phaser.io/) — Large set of examples and sample games. (not read: fetch limit)
- [Phaser v3 to v4 migration guide](https://github.com/phaserjs/phaser/blob/master/changelog/v4/4.0/MIGRATION-GUIDE.md) — Upgrade guide for existing users. (not read: fetch limit)

### In brief

- [Google will penalise back-button hijacking](https://developers.google.com/search/blog/2026/04/back-button-hijacking) — Search Central post saying sites that interfere with users' browser-history navigation will be demoted in results from June. (not read: fetch limit)
- [TanStack Start adds experimental React Server Components](https://tanstack.com/blog/react-server-components) — TanStack's full-stack React framework gains experimental RSC support. (not read: fetch limit)

### Releases

- [Bun v1.3.12](https://bun.com/blog/bun-v1.3.12) — Adds `Bun.WebView`, a headless browser automation API with WebKit and Chrome backends, terminal Markdown rendering with `bun ./file.md`, and an in-process `Bun.cron()` scheduler that runs on UTC, never overlaps runs and can be stopped with `using` or `.unref()`.
- [React 19.2.5](https://github.com/facebook/react/releases/tag/v19.2.5), [19.1.6](https://github.com/facebook/react/releases/tag/v19.1.6) and [19.0.5](https://github.com/facebook/react/releases/tag/v19.0.5) — Patch releases that fix a React Server Components vulnerability. (not read: fetch limit)
- [React Native 0.85](https://reactnative.dev/blog/2026/04/07/react-native-0.85) — New animation backend and devtools improvements. (not read: fetch limit)
- [pnpm v11.0 RC 0](https://github.com/pnpm/pnpm/releases/tag/v11.0.0-rc.0) — First release candidate of pnpm 11. (not read: fetch limit)
- [React Three Fiber 9.6](https://github.com/pmndrs/react-three-fiber/releases/tag/v9.6.0), [Electron 41.2](https://github.com/electron/electron/releases/tag/v41.2.0) and [DOMPurify 3.4](https://github.com/cure53/DOMPurify/releases/tag/3.4.0) — Other point releases of the week. (not read: fetch limit)

### Articles and videos

- [Installing every Firefox extension](https://jack.cab/blog/every-firefox-extension) — A developer scripts the download and install of the whole Firefox add-on catalogue and reports the oddities found inside. (not read: fetch limit)
- [Uses for nested promises](https://blog.jcoglan.com/2026/03/23/uses-for-nested-promises/) — James Coglan revisits the 2013 Promises/A+ debate on whether promises should flatten and, after a real concurrency problem, now sees value in promises of promises. (not read: fetch limit)
- [Promises/A+ issue #94](https://github.com/promises-aplus/promises-spec/issues/94) — The original "monads" discussion about promise flattening that the post revisits. (not read: fetch limit)
- [You can't cancel a promise (except sometimes you can)](https://www.inngest.com/blog/hanging-promises-for-control-flow) — Inngest's SDK halts workflow functions by awaiting a promise that never resolves, which stops execution without errors and lets GC reclaim it, so steps can be checkpointed before serverless timeouts and resumed.
- [Parse, don't validate (in a language that doesn't want you to)](https://cekrem.github.io/posts/parse-dont-validate-typescript/) — Using branded types and discriminated unions so TypeScript carries proof that validation already happened, removing repeated defensive checks. (not read: fetch limit)
- [The Intl API: the best browser API you're not using](https://polypane.app/blog/the-intl-api-the-best-browser-api-youre-not-using/) — Code-heavy tour of formatting dates, numbers, lists and plurals with `Intl`. (not read: fetch limit)
- [Making our frontend unit tests much faster with @swc/jest](https://tech.small-improvements.com/making-our-frontend-unit-tests-much-faster-with-swc-jest/) — A team cut test runs from 15 s to 4 s by switching to the SWC transformer. (not read: fetch limit)
- [Custom page transitions in Astro with Barba.js and GSAP](https://tympanus.net/codrops/2026/04/08/creating-custom-page-transitions-in-astro-with-barba-js-and-gsap/) — Codrops tutorial on animated route transitions. (not read: fetch limit)
- [The uphill climb of making diff lines performant](https://github.blog/engineering/architecture-optimization/the-uphill-climb-of-making-diff-lines-performant/) — GitHub engineers on speeding up rendering of diff lines in large pull requests. (not read: fetch limit)
- [Building a JavaScript runtime with QuickJS](https://healeycodes.com/building-a-runtime-with-quickjs) — Andrew Healey builds a small JS runtime on the QuickJS engine. (not read: fetch limit)

### Elsewhere

- [Windows 95 as an Electron app v5.0](https://github.com/felixrieseberg/windows95/releases/tag/v5.0.0) — Big release of the v86-based emulator app: mount a host folder as Z:, ISOs as CD-ROMs, shared clipboard and better networking. (not read: fetch limit)
- [JSPaint](https://github.com/1j01/jspaint) — New release of the MS Paint remake in the browser. (not read: fetch limit)
- [Adding JavaScript modules to the web platform](https://blog.whatwg.org/js-modules) — Domenic Denicola's post from ten years ago on bringing ES modules to browsers. (not read: fetch limit)
- [GitHub stacked PRs (private preview)](https://github.github.com/gh-stack/) — GitHub feature for splitting large changes into dependent pull requests. (not read: fetch limit)
- [TanStack Router, Start and Query support Solid 2.0](https://tanstack.com/blog/tanstack-start-solid-v2) — Beta support for the next Solid. (not read: fetch limit)
- [Chat with the npmx developers](https://www.igalia.com/chats/npmxyz) — 50-minute Igalia conversation (with transcript) about the npmx registry browser. (not read: fetch limit)

## Packages and tools

- [bun](https://www.npmjs.com/package/bun) — JS runtime; 1.3.12 adds `Bun.WebView` headless automation and in-process `Bun.cron()`. · area: runtime
- [lit](https://www.npmjs.com/package/lit) — Web components library MDN's new frontend is built on. · area: frontend-ui
- [@rspack/core](https://www.npmjs.com/package/@rspack/core) — Rust-based bundler behind MDN's ~2 s dev start-up. · area: build-tooling
- [phaser](https://www.npmjs.com/package/phaser) — 2D game framework, now v4.0 with agent skill files. · area: frontend-ui
- [react](https://www.npmjs.com/package/react) — 19.2.5, 19.1.6 and 19.0.5 patch an RSC vulnerability. · area: frontend-ui
- [react-native](https://www.npmjs.com/package/react-native) — 0.85 with a new animation backend. · area: frontend-ui
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start, now with experimental RSC. · area: web-frameworks
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager, v11 release candidate. · area: build-tooling
- [@react-three/fiber](https://www.npmjs.com/package/@react-three/fiber) — React renderer for three.js, 9.6. · area: frontend-ui
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework, 41.2. · area: frontend-ui
- [dompurify](https://www.npmjs.com/package/dompurify) — HTML sanitiser against XSS, 3.4. · area: security
- [inngest](https://www.npmjs.com/package/inngest) — Durable workflow SDK that halts functions with never-resolving promises. · area: messaging-queues
- [@swc/jest](https://www.npmjs.com/package/@swc/jest) — SWC-based Jest transformer, much faster than the default. · area: testing
- [boneyard](https://boneyard.vercel.app/overview) — Generates skeleton loading screens by snapshotting your real UI; React, Preact, React Native, Vue, Svelte and Angular. · area: frontend-ui
- [micro-ml](https://github.com/AdamPerlinski/micro-ml) — ~56 KB WASM library for regression, smoothing, clustering and classification without TensorFlow.js. · area: ai-llm
- [ink](https://www.npmjs.com/package/ink) — React for terminal UIs; v7 requires React 19.2 and uses `useEffectEvent`. · area: cli-terminal
- [web-audio-api](https://github.com/audiojs/web-audio-api) — Full Web Audio API for Node and Bun, to play or render audio to file; works with Tone.js. · area: utilities
- [syncpack](https://www.npmjs.com/package/syncpack) — Finds and fixes dependency version mismatches across a monorepo and enforces policies in CI. · area: build-tooling
- [@mantine/core](https://www.npmjs.com/package/@mantine/core) — React component suite; 9.0 adds calendar scheduling components. · area: frontend-ui
- [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) — WebAssembly SQLite with JS virtual filesystems for browser storage. · area: databases-orms
- [gridstack](https://www.npmjs.com/package/gridstack) — Drag-and-drop dashboard grids, 12.6. · area: frontend-ui
- [@formulajs/formulajs](https://www.npmjs.com/package/@formulajs/formulajs) — Excel formula functions in JavaScript, 4.6. · area: utilities
- [lexical](https://www.npmjs.com/package/lexical) — Meta's extensible text editor framework, 0.43. · area: frontend-ui
- [v86](https://github.com/copy/v86) — x86 emulator in JavaScript and WASM. · area: runtime
- [QuickJS](https://bellard.org/quickjs/) — Small embeddable JavaScript engine. · area: runtime
- [JSON Alexander](https://github.com/wesbos/JSON-Alexander) — JSON viewer browser extension from Wes Bos. · area: utilities
- [npmx](https://npmx.dev/) — Alternative browser for the npm registry. · area: build-tooling

## Worth learning next

- Bun.cron versus a separate scheduler (node-cron, BullMQ repeatable jobs) for in-process jobs in a Node backend: what you gain by sharing pools, and what breaks with multiple replicas.
- Branded types plus a parsing layer (zod or valibot) at API boundaries so handlers never re-validate.

## Source

- Issue on the web: https://javascriptweekly.com/issues/781
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8d281918857c8)
