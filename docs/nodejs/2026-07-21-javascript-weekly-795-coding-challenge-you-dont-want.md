---
title: "JavaScript Weekly #795: The coding challenge you don't want to pass"
source: "JavaScript Weekly"
date: 2026-07-21
topic: nodejs
tags: [javascript, malware, social-engineering, frontend-frameworks, parsers, web-apis]
link: "https://javascriptweekly.com/issues/795"
gmail_thread: "19f85b9b1139c9bf"
---

## Summary

This week's JavaScript Weekly leads with a side-by-side benchmark of the same app built in many frontend frameworks and with Nuxt 4.5 (Vite 8, Rspack 2, experimental SSR streaming; Nuxt 3 reaches end of life on July 31). The headline security story is a North Korean "fake job interview" campaign that hides credential-stealing malware in SVG images inside a JavaScript coding challenge. Also covered: Vue 3.6 RC with Vapor Mode, Angular moving to yearly majors, official ESLint migration codemods, the Web Locks API, a data-oriented Zig parser that beats Oxc and SWC, and a long list of library releases.

## Key takeaways

- Treat take-home "coding challenges" from unknown recruiters as untrusted code: the documented campaign hides malware in SVGs inside the repo and steals credentials when the candidate runs it, and attacks on job-seeking developers are rising. Run such code only in a throwaway VM or container.
- Nuxt 3 goes end of life on July 31, 2026; Nuxt 4.5 brings Vite 8, Rspack 2 and experimental SSR streaming in preparation for Nuxt 5.
- Angular is switching to one major release a year (v23 in June 2027), which slows the upgrade treadmill.
- ESLint now ships official codemods for v8 to v9 and v9 to v10 config migrations.
- The Web Locks API lets same-origin tabs and workers coordinate with named locks, useful for keeping only one tab refreshing a token or syncing data.
- Data-oriented design (flat arrays, cache-friendly layouts) is how the Zig-based Yuku parser outpaces Oxc, SWC and Babel.
- np 12 adds npm 12 and staged publishing support, and Pinia 4 goes ESM only.

## Links

- [Framework Benchmarks](https://framework-benchmarks.as93.net/) — The same app built and measured across Angular, Solid, React, Alpine.js and more, comparing bundle size, build time and UX metrics. (not read: fetch limit)
- [Stack Match](https://stack-match.as93.net/) — Pick your framework criteria and see the best matches. (not read: fetch limit)
- [Nuxt 4.5](https://nuxt.com/blog/v4-5) — Release notes: Vite 8, Rspack 2, experimental SSR streaming, a `useLayout` composable and Nuxt 5 groundwork. (not read: fetch limit)

### In brief

- [Vue 3.6.0 RC 1](https://github.com/vuejs/core/releases/tag/v3.6.0-rc.1) — Release candidate with Vapor Mode now feature complete. (not read: fetch limit)
- [Angular yearly release cadence PR](https://github.com/angular/angular/pull/69817) — Change moving Angular to one major per year. (not read: fetch limit)
- [Announcing Angular v22](https://blog.angular.dev/announcing-angular-v22-c52bb83a4664) — The previous major release, a year before v23. (not read: fetch limit)
- [ESLint codemods for migrations](https://eslint.org/blog/2026/07/eslint-codemod-migrations/) — Official codemods that automate v8→v9 and v9→v10 upgrades. (not read: fetch limit)
- [Speakers of the first Three.js conference](https://tympanus.net/codrops/2026/07/16/meet-the-speakers-of-the-first-three-js-conference/) — The official Three.js conference in Paris on September 10-11. (not read: fetch limit)

### Releases

- [Preact 11.0 Beta 2](https://github.com/preactjs/preact/releases/tag/11.0.0-beta.2) — One of the last betas before Preact 11. (not read: fetch limit)
- [Preact v11 upgrade guide](https://preactjs.com/guide/v11/upgrade-guide/) — Migration guide for the coming major. (not read: fetch limit)
- [WebStorm 2026.2](https://blog.jetbrains.com/webstorm/2026/07/webstorm-2026-2/) — Adds TypeScript 7 support and better Svelte and Vue support. (not read: fetch limit)
- [Astro 7.1](https://astro.build/blog/astro-710/) — Minor release of the content-site framework. (not read: fetch limit)
- [Rslint 0.7](https://github.com/web-infra-dev/rslint/releases/tag/v0.7.0) — Release of the fast TypeScript-based linter. (not read: fetch limit)
- [Rolldown 1.2](https://github.com/rolldown/rolldown/releases/tag/v1.2.0) — Release of the Rust bundler behind Vite. (not read: fetch limit)
- [actions/setup-node v7](https://github.com/actions/setup-node/releases/tag/v7.0.0) — New major of the GitHub Action that installs Node.js in CI. (not read: fetch limit)

### Articles and videos

- [How a fake interview's coding challenge steals credentials](https://www.elastic.co/security-labs/contagious-interview-malware-svg-steganography) — Elastic Security Labs dissects a North Korean "Contagious Interview" campaign hiding malware in SVG images inside a JavaScript interview task. (not read: fetch limit)
- [LinkedIn backdoor](https://roman.pt/posts/linkedin-backdoor/) — A developer's first-hand account of being targeted with a malicious repo through a recruiter approach. (not read: fetch limit)
- [Handling concurrency on the web with the Web Locks API](https://tech.olx.com/handling-concurrency-on-the-web-with-web-locks-api-163b7e07eddd) — OLX engineering on using browser locks so tabs and workers of one origin coordinate shared work. (not read: fetch limit)
- [Web Locks API (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API) — Reference for requesting and releasing named locks. (not read: fetch limit)
- [Engineering high-performance parsers with data-oriented design](https://www.arshad.fyi/writings/engineering-high-performance-parsers) — How data-oriented design made the Zig-based Yuku JavaScript parser faster than Oxc, SWC and Babel. (not read: fetch limit)
- [Yuku performance](https://yuku.fyi/#performance) — Benchmark numbers for the parser. (not read: fetch limit)
- [Yuku playground](https://playground.yuku.fyi/) — Try the parser in the browser. (not read: fetch limit)
- [HTML in Canvas: rendering real DOM inside canvas](https://agustinbarrientos.com/writing/senior-eye/html-in-canvas/) — A look at drawing live DOM content into a canvas element. (not read: fetch limit)
- [The framework wars are over: why no one dethroned React](https://www.youtube.com/watch?v=mxRjJPoWBE4) — Kent C. Dodds' 11-minute take on React's staying power. (not read: failed)

### Elsewhere in the ecosystem

- [Java documentary](https://www.youtube.com/watch?v=ZqGSg4b_cZA) — 74-minute documentary on Java's history. (not read: failed)
- [Vite documentary](https://www.youtube.com/watch?v=bmWQqAKLgT4) — Earlier documentary from the same makers. (not read: failed)
- [Angular documentary](https://www.youtube.com/watch?v=cRC9DlH45lA) — Earlier documentary from the same makers. (not read: failed)
- [Node.js documentary](https://www.youtube.com/watch?v=LB8KwiiUGy0) — Earlier documentary from the same makers. (not read: failed)
- [ReactBench](https://www.reactbench.com/) — Coding-agent evaluation on building realistic, working React apps; GPT 5.6 leads for now. (not read: fetch limit)
- [shadcn/typeset](https://ui.shadcn.com/docs/changelog/2026-07-typeset) — Typography system for styling rendered HTML. (not read: fetch limit)
- [The Cloudflare Blog](https://blog.cloudflare.com/) — Now rebuilt on EmDash. (not read: fetch limit)
- [EmDash](https://blog.cloudflare.com/emdash-wordpress/) — Cloudflare's Astro-based "spiritual successor to WordPress". (not read: fetch limit)
- [js13kGames 2026](https://js13kgames.com/2026/) — Game jam with a 13 KB limit; theme on August 13, submissions due September 13. (not read: fetch limit)
- [Top 100 starred JavaScript projects](https://github.com/EvanLi/Github-Ranking/blob/master/Top100/JavaScript.md) — Updated ranking of the most-starred JavaScript repos. (not read: fetch limit)

## Packages and tools

- [Nuxt](https://www.npmjs.com/package/nuxt) — Full-stack Vue framework; 4.5 adds Vite 8, Rspack 2 and experimental SSR streaming. · area: web-frameworks
- [vue](https://www.npmjs.com/package/vue) — Vue 3.6 RC with Vapor Mode feature complete. · area: frontend-ui
- [@angular/core](https://www.npmjs.com/package/@angular/core) — Angular, moving to a yearly major release. · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — Linter; now has official migration codemods. · area: build-tooling
- [three](https://www.npmjs.com/package/three) — Three.js 3D library, getting its first official conference. · area: frontend-ui
- [preact](https://www.npmjs.com/package/preact) — Small React alternative; 11.0 beta 2. · area: frontend-ui
- [WebStorm](https://www.jetbrains.com/webstorm/) — JetBrains JavaScript IDE; 2026.2 adds TypeScript 7 support. · area: build-tooling
- [astro](https://www.npmjs.com/package/astro) — Content-focused web framework; 7.1 released. · area: web-frameworks
- [Rslint](https://github.com/web-infra-dev/rslint) — Fast linter for TypeScript and JavaScript; 0.7 released. · area: build-tooling
- [rolldown](https://www.npmjs.com/package/rolldown) — Rust bundler; 1.2 released. · area: build-tooling
- [actions/setup-node](https://github.com/actions/setup-node) — GitHub Action for installing Node.js; v7 released. · area: devops-infra
- [xyOps](https://xyops.io/) — Sponsor: self-hosted, BSD-licensed ops automation for jobs, runbooks, metrics and alerts, from the Cronicle team. · area: devops-infra
- [Yuku](https://yuku.fyi/) — Zig-based JavaScript parser and analyzer built with data-oriented design. · area: build-tooling
- [Flint](https://microsoft.github.io/flint-chart/) — Microsoft Research chart spec that compiles to Vega-Lite, ECharts or Chart.js. · area: frontend-ui
- [TimescaleDB](https://www.tigerdata.com/) — Sponsor: Postgres extension for real-time analytics. · area: databases-orms
- [unwasm](https://github.com/unjs/unwasm) — Build-time tooling to import `.wasm` files like ES modules. · area: build-tooling
- [BotKit](https://botkit.fedify.dev/) — Framework for standalone ActivityPub bots on Deno, Node.js or Cloudflare Workers. · area: web-frameworks
- [colorjs.io](https://www.npmjs.com/package/colorjs.io) — Color library following current specs; 0.7 adds color spaces and a new gamut mapping method. · area: utilities
- [travels](https://github.com/mutativejs/travels) — Framework-agnostic undo/redo based on JSON patches; 2.1. · area: utilities
- [gridstack](https://www.npmjs.com/package/gridstack) — Drag-and-drop responsive dashboard layouts; 13.0. · area: frontend-ui
- [np](https://www.npmjs.com/package/np) — "Better npm publish"; 12.0 adds npm 12 and staged publishing. · area: cli-terminal
- [@kolkov/angular-editor](https://github.com/kolkov/angular-editor) — WYSIWYG rich text editor for Angular 22+; 3.1. · area: frontend-ui
- [pinia](https://www.npmjs.com/package/pinia) — Vue state management; 4.0 is leaner and ESM only. · area: frontend-ui
- [@slack/bolt](https://www.npmjs.com/package/@slack/bolt) — Slack's framework for building Slack apps; 5.0. · area: web-frameworks
- [Meticulous](https://www.meticulous.ai/) — Classified: autonomous frontend testing to catch regressions. · area: testing

## Worth learning next

- How "Contagious Interview" style attacks work and how to sandbox untrusted repos (devcontainers, disposable VMs, no secrets mounted) while job hunting.
- Data-oriented design for performance-sensitive Node.js code: typed arrays and struct-of-arrays layouts.

## Source

- Issue on the web: https://javascriptweekly.com/issues/795
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f85b9b1139c9bf)
