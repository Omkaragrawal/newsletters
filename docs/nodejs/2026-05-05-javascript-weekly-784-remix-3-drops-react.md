---
title: "Remix 3 drops React"
source: "JavaScript Weekly"
date: 2026-05-05
topic: nodejs
tags: [javascript-weekly, nodejs-releases, remix, temporal-api, bun, digest]
link: "https://javascriptweekly.com/issues/784"
gmail_thread: "19df9261dd36f7ad"
---

## Summary

JavaScript Weekly #784 leads with Remix 3 entering beta as a web-standards-first full-stack framework with its own component model and no React, and Node.js 26.0.0 shipping with the Temporal API on by default, V8 14.6 and Undici 8. Also: a proposal to make Vitest framework-agnostic, Bun's experimental Rust port, Deno's `import defer`, PM2 7.0 with Bun support, Mozilla's WAICT prototype for verifying served JavaScript, and a long tools list.

## Key takeaways

- Node.js 26 is Current until October, when it becomes LTS: Temporal API enabled by default (time to plan moving off Moment/date libraries), V8 14.6 and Undici 8 behind `fetch`.
- Remix 3 is no longer a React framework; React Router v7 is where the old Remix ideas live, so existing Remix 2 apps should follow React Router rather than Remix 3.
- PM2 7.0 refactors to cut its dependency footprint and extends cluster mode and the monitoring agent to Bun apps.
- WAICT (Web Application Integrity, Consistency and Transparency) is an emerging spec to cryptographically verify that browser JavaScript matches what a site published; prototype in Firefox Nightly.
- Cost lesson: a $134 Cloudflare D1 bill was cut 95% by fixing query patterns in a SvelteKit + Drizzle app; serverless SQLite bills by rows read.
- Bun's Rust port is an experiment with no plan to switch; some developers worry about Bun's direction after Anthropic acquired it.

## Links

### Top stories

- [Remix 3 beta preview](https://remix.run/blog/remix-3-beta-preview) — Remix 3 becomes a full-stack, web-standards-first framework with its own UI component model and no React dependency. (not read: fetch limit)
- [Remix vs Next.js](https://bejamas.com/hub/guides/remix-vs-nextjs) — Comparison guide from when Remix was positioned as a Next.js alternative. (not read: fetch limit)
- [Shopify acquires Remix](https://techcrunch.com/2022/10/31/shopify-acquires-remix-to-bolster-its-storefront-design-tools/) — 2022 report on Shopify buying Remix for its storefront tooling. (not read: fetch limit)
- [React Router v7](https://remix.run/blog/react-router-v7) — The 2024 release that folded Remix's core ideas into React Router. (not read: fetch limit)
- [Node.js 26.0.0 (Current)](https://nodejs.org/en/blog/release/v26.0.0) — Release notes: Temporal on by default, V8 14.6, Undici 8; Current until promoted to LTS in October. (not read: fetch limit)
- [Temporal API explained (Bloomberg)](https://bloomberg.github.io/js-blog/post/temporal/) — Bloomberg's write-up on the Temporal date/time API they helped standardise. (not read: fetch limit)

### In brief

- [Vitest framework-agnostic proposal](https://github.com/vitest-dev/vitest/discussions/10271) — A maintainer proposes decoupling Vitest from Vite to support other build tools and runtimes. (not read: fetch limit)
- [Hacker News thread on Bun's Rust port](https://news.ycombinator.com/item?id=48016880) — Discussion of an effort to port Bun from Zig to Rust. (not read: fetch limit)
- [Bun Rust port commit](https://github.com/oven-sh/bun/commit/46d3bc29f270fa881dd5730ef1549e88407701a5) — The commit that sparked the discussion. (not read: fetch limit)
- [Jarred Sumner's reply](https://news.ycombinator.com/item?id=48019226) — Bun's creator says the Rust port is an experiment with no long-term intent to switch for now. (not read: fetch limit)
- [What's new in Svelte: May 2026](https://svelte.dev/blog/whats-new-in-svelte-may-2026) — Svelte's monthly roundup. (not read: fetch limit)
- [Thoughtworks Technology Radar: Svelte](https://www.thoughtworks.com/radar/languages-and-frameworks/summary/svelte) — Svelte's entry on the latest Radar. (not read: fetch limit)
- [Deno import defer PR](https://github.com/denoland/deno/pull/32360) — Experimental support for deferred module evaluation, possibly the first runtime with it. (not read: fetch limit)
- [TC39 proposal: Deferring module evaluation](https://github.com/tc39/proposal-defer-import-eval) — The `import defer` proposal itself. (not read: fetch limit)

### Releases

- [PM2 7.0](https://github.com/Unitech/pm2/releases/tag/v7.0.0) — Refactor with a much smaller dependency tree; cluster mode and monitoring now work for Bun apps. (not read: fetch limit)
- [Astro 6.2 and v7 alpha](https://astro.build/blog/astro-620/) — Astro 6.2 plus a preview of a Vite 8, Rust-compiler-based v7. (not read: fetch limit)
- [Electron 41.5](https://github.com/electron/electron/releases/tag/v41.5.0) — Adds Touch ID for WebAuthn on macOS. (not read: fetch limit)
- [Ember 6.12](https://blog.emberjs.com/ember-released-6-12/) — Final 6.x release before Ember 7. (not read: fetch limit)
- [ESLint 10.3](https://eslint.org/blog/2026/05/eslint-v10.3.0-released/) — Minor ESLint release. (not read: fetch limit)
- [Zod 4.4](https://github.com/colinhacks/zod/releases/tag/v4.4.0) — Minor release of the schema validation library. (not read: fetch limit)
- [Babylon.js 9.5](https://github.com/BabylonJS/Babylon.js/releases/tag/9.5.0) — 3D engine release. (not read: fetch limit)

### Articles and videos

- [Testing Vue components in the browser](https://jvns.ca/blog/2026/05/02/testing-vue-components-in-the-browser/) — Julia Evans runs component integration tests entirely in the browser and covers mounting, waiting on the DOM, forms and coverage. (not read: fetch limit)
- [Trustworthy JavaScript for the open web](https://hacks.mozilla.org/2026/05/trustworthy-javascript-for-the-open-web/) — Mozilla on WAICT for verifying served JavaScript, with a Firefox Nightly prototype. (not read: fetch limit)
- [Improving the trustworthiness of JavaScript on the web](https://blog.cloudflare.com/improving-the-trustworthiness-of-javascript-on-the-web/) — Cloudflare's full explainer of the WAICT design. (not read: fetch limit)
- [I Got a $134 Cloudflare D1 Bill: Here's How I Cut It 95%](https://fullstacksveltekit.com/blog/cloudflare-d1-bill) — Fixing costly query patterns in SvelteKit on Workers with D1 and Drizzle. (not read: fetch limit)
- [I Am Worried About Bun](https://wwj.dev/posts/i-am-worried-about-bun/) — Concerns about Bun's long-term direction after the Anthropic acquisition. (not read: fetch limit)
- [Bun joins Anthropic](https://bun.com/blog/bun-joins-anthropic) — Bun's announcement of the acquisition. (not read: fetch limit)
- [Making Bluetooth Low Energy Work with JavaScript](https://dev.to/blackscripts/making-bluetooth-low-energy-work-with-javascript-1b5n) — Practical guide to BLE from JS. (not read: fetch limit)

### Elsewhere in the ecosystem

- [Ladybird April 2026 update](https://ladybird.org/newsletter/2026-04-30/) — The independent browser's progress on its JS engine and CSS ahead of an alpha later this year. (not read: fetch limit)
- [Crashcat examples](https://crashcat.dev/examples/) — Demos for a JS 3D rigid-body physics library. (not read: fetch limit)

## Packages and tools

- [Remix](https://remix.run) — Full-stack web framework; v3 beta drops React for its own component model. · area: web-frameworks
- [Node.js 26](https://nodejs.org/en/blog/release/v26.0.0) — Current release with Temporal, V8 14.6 and Undici 8. · area: runtime
- [vitest](https://www.npmjs.com/package/vitest) — Vite-native test runner; proposal to go framework-agnostic. · area: testing
- [Bun](https://bun.com) — JS runtime and toolkit; experimental Rust port. · area: runtime
- [Deno](https://deno.com) — Runtime adding experimental `import defer`. · area: runtime
- [pm2](https://www.npmjs.com/package/pm2) — Node.js process manager; v7 slims dependencies and supports Bun in cluster mode. · area: devops-infra
- [astro](https://www.npmjs.com/package/astro) — Content-site framework; v6.2 and v7 alpha. · area: web-frameworks
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; 41.5 adds Touch ID for WebAuthn. · area: frontend-ui
- [ember-source](https://www.npmjs.com/package/ember-source) — Ember.js; 6.12 is the last 6.x. · area: web-frameworks
- [eslint](https://www.npmjs.com/package/eslint) — JS linter; 10.3. · area: build-tooling
- [zod](https://www.npmjs.com/package/zod) — Schema validation; 4.4. · area: data-validation
- [babylonjs](https://www.npmjs.com/package/babylonjs) — 3D engine; 9.5. · area: frontend-ui
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM used in the D1 cost write-up. · area: databases-orms
- [animejs](https://www.npmjs.com/package/animejs) — Animation engine; 4.4 adds scrambleText and auto-grid stagger. · area: frontend-ui
- [Formisch](https://github.com/open-circle/formisch) — Headless, schema-based form library across React, Vue, Svelte, Solid, Qwik and Preact using Valibot. · area: frontend-ui
- [opentype.js](https://github.com/opentypejs/opentype.js) — Read and write OpenType fonts in browser and Node; 1.3.5 previews 2.0. · area: utilities
- [view-transitions-mock](https://github.com/GoogleChromeLabs/view-transitions-mock) — Non-visual polyfill so same-document View Transitions code has one path. · area: frontend-ui
- [Mediabunny](https://github.com/Vanilagy/mediabunny) — Read, write and convert media in the browser; 1.42 adds HLS. · area: utilities
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 11.0.5 bugfixes after 11.0. · area: build-tooling
- [Electrobun](https://blackboard.sh/electrobun/docs/) — Tiny cross-platform desktop apps on Bun; 1.18. · area: frontend-ui
- [react-hotkeys-hook](https://www.npmjs.com/package/react-hotkeys-hook) — React keyboard shortcut hook; 5.3. · area: frontend-ui
- [rxdb](https://www.npmjs.com/package/rxdb) — Local-first reactive JS database; 17.2. · area: databases-orms
- [Crashcat](https://crashcat.dev/) — JS 3D rigid-body physics library. · area: frontend-ui
- [Agentic Inbox](https://github.com/cloudflare/agentic-inbox) — Cloudflare's open-source self-hosted email app on React 19 and React Router 7. · area: ai-llm
- [Ladybird](https://ladybird.org/) — Independent browser with its own engine. · area: frontend-ui
- [Portless](https://github.com/vercel-labs/portless) — Run local dev servers on friendly `.localhost` HTTPS hostnames instead of ports. · area: cli-terminal
- [Thales](https://github.com/jessealama/thales) — TypeScript-to-Lean compiler for reasoning about a TS subset. · area: build-tooling

## Worth learning next

- Temporal API in Node 26: `Temporal.ZonedDateTime` and `Temporal.Instant` for timezone-safe scheduling and billing code.
- Undici 8 changes and what they mean for `fetch` and HTTP clients in Node services.
- Query cost on serverless databases (D1, PlanetScale, Neon): rows-read billing and index use.

## Source

- Issue on the web: https://javascriptweekly.com/issues/784
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df9261dd36f7ad)
