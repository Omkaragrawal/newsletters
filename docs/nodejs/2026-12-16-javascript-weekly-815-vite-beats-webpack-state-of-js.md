---
title: "JavaScript Weekly #815: Vite finally beats webpack in the State of JS"
source: "JavaScript Weekly"
date: 2026-12-16
topic: nodejs
tags: [javascript, build-tools, bun, npm, typescript, supply-chain]
link: "https://javascriptweekly.com/issues/815"
gmail_thread: "1a27b42b55354f9b"
---

## Summary

Issue #815 leads with the State of JavaScript 2026 results: Vite overtakes webpack in usage, self-reported AI-written code jumps to a median of 75%, and Zed becomes the #2 editor. Also: Temporal now ships in every major browser, npm's end-of-February cut-off for 2FA-bypass publish tokens, Cloudflare rewriting its Git engine from Zig to TypeScript, Ramp's 3x faster CI with Bun, and releases of pnpm 13 alpha, Rolldown 1.5, Playwright 1.66, Hono security fixes and Node.js 27 alpha.

## Key takeaways

- npm will stop direct publishing with 2FA-bypass granular tokens on 28 February 2027 and expire those tokens; CI that publishes with one must move to trusted publishing (OIDC) or staged publishing, where a maintainer approves each release with 2FA.
- Ramp cut CI from 6 to 2 minutes by replacing four tools (formatter, linter, `tsc`, Vitest) with Bun built-ins, balancing shards by recorded file times, running only tests a diff can reach, and parallelising lint, typecheck, build and tests.
- Cloudflare first wrote its Git engine in Zig/WASM to fit Durable Objects' 128 MB limit; once pushes streamed straight into SQLite, memory scaled with one object rather than the whole push, which made a TypeScript rewrite possible, shipped behind a flag with no data migration.
- State of JS 2026: Vite now leads usage over webpack (Rolldown leads satisfaction); Next.js is most used but least liked, while Astro and TanStack Start score over 90% satisfaction.
- The Temporal date/time API is now in all major browsers after Safari 27.3.
- Hono 5.0.3 and 4.13.27 fix middleware and request-validation security issues; Node.js 27 alpha makes text imports (`with { type: "text" }`) unflagged.

## Links

- [State of JavaScript 2026 results](https://2026.stateofjs.com/en-US/) — Landing page for the 2026 survey (2,627 respondents, run 5 November to 5 December), whose introduction notes that AI now dominates developer conversation while JavaScript stays the language of the web.
- [State of JS 2026: build tools](https://2026.stateofjs.com/en-US/libraries/build-tools/) — Vite has overtaken webpack as the most-used build tool for the first time in over a decade, Rolldown ranks first for satisfaction, and respondents have tried a median of five build tools.
- [State of JS 2026: AI usage](https://2026.stateofjs.com/en-US/ai-usage/) — Claude Code is the most-mentioned AI coding tool; the median share of code produced with AI rose from 25% to 75% in a year, and respondents lean slightly negative on AI's effect on their mood.
- [State of JS 2026: meta-frameworks](https://2026.stateofjs.com/en-US/libraries/meta-frameworks/) — Next.js is still the most-used meta-framework but ranks last for satisfaction, TanStack Start draws the most interest, and common pain points are cognitive load, Next.js lock-in and server-client communication.
- [State of JS 2026: conclusion](https://2026.stateofjs.com/en-US/conclusion/) — Sacha Greif calls the tenth edition the end of an era shaped by AI-written code, and says he is unsure whether the survey will return in 2027 or in its current form.
- [Contemporary web architecture guidance](https://infrequently.org/2026/12/contemporary-web-architecture-guidance/) — Alex Russell's eleven principles for new sites, starting with multi-page apps and as little client-side JavaScript as possible. (not read: failed)

### In brief

- [WebKit features in Safari 27.3](https://webkit.org/blog/18661/webkit-features-for-safari-27-3/) — Safari 27.3 adds the Temporal API, CSS custom functions, conditionals, corner shapes and random values, hint popovers and light-dismiss dialogs, plus Vertical Tabs and an adaptive dark mode.
- [Temporal on MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal) — MDN reference for Temporal, a built-in namespace that replaces Date with types such as Instant, ZonedDateTime, PlainDate and Duration, with time zone, calendar and arithmetic support.
- [Bun breaking-changes PR for 1.5](https://github.com/oven-sh/bun/pull/50413) — Open PR collecting Bun 1.5's breaking changes as separate commits, including `bun run`/`bunx` defaulting to Bun instead of Node, fetch network errors becoming `TypeError`, and uncaught errors ending the process.
- [Web Install API (Microsoft Edge)](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) — Edge's Web Install API lets a site show an install button for its own or another site's web app while the browser runs the install flow; on by default in Edge and Chrome 158+ on desktop platforms.
- [ESLint fundraising for its roadmap](https://eslint.org/blog/2026/12/fundraising-for-eslint-roadmap/) — ESLint asks for monthly donations to rise from about $8,600 to $20,000 to pay the team for its modernization plan and maintenance, after spending about $58,000 more than it took in last year.

### Releases

- [Astro 7.5](https://astro.build/blog/astro-750/) — Astro 7.5 makes build output relocatable so `dist/` can move without a rebuild, adds a Rust image service and a server-island route prefix, and previews storage drivers such as SQLite for large content collections.
- [ESLint 10.17](https://eslint.org/blog/2026/12/eslint-v10.17.0-released/) — `--fix` no longer changes code for rules suppressed in the suppressions file, alongside speedups in config merging, scope analysis and the token index, and many rule fixes.
- [pnpm 13 alpha](https://github.com/pnpm/pnpm/releases/tag/v13.0.0-alpha.0) — First pnpm 13 alpha makes the global virtual store and the v13 lockfile the defaults, takes peer dependencies only from the declaring project, and drops many deprecated settings and the `@pnpm/exe` package.
- [pnpm global virtual store](https://pnpm.io/global-virtual-store) — Docs for the option that keeps one shared package directory in the store, so each project's `node_modules` holds only symlinks; most useful with several checkouts of one project, such as git worktrees.
- [Rolldown 1.5](https://github.com/rolldown/rolldown/releases/tag/v1.5.0) — Rolldown 1.5 reports 13 to 20% faster CLI builds and up to 12% lower peak memory than 1.4, up to 15% faster Vite builds, and stabilises inline chunks.
- [React Native 0.89](https://reactnative.dev/blog/2026/12/09/react-native-0.89) — Swift Package Manager becomes the default for new iOS projects, the Shared Animation Backend is on by default, and the release adds iPhone Duo support, `structuredClone`, `useAppState` and React DevTools 8.
- [Jasmine 7.1](https://github.com/jasmine/jasmine/releases/tag/v7.1.0) — Test framework release. (not read: failed)
- [jsdom 31.3](https://github.com/jsdom/jsdom/releases/tag/v31.3.0) — Removes `window.XPathException` and direct construction of XPath objects in favour of `document.createExpression()`, adds namespace resolver support, and fixes XPath, cookie, iframe and DOM bugs.
- [eslint-plugin-unicorn 81](https://github.com/sindresorhus/eslint-plugin-unicorn/releases/tag/v81.0.0) — Breaking: `no-null` now also flags the `null` type in TypeScript unions such as `string | null`; adds new rules including `prefer-map-get`, plus many fixes.

### Articles and videos

- [Multiple return values, without boxing](https://jnkr.tech/blog/unboxed-multiple-returns) — Pass reusable setter functions to a callback instead of allocating an object per call, with a TypeScript trick to keep it type-safe. (not read: failed)
- [Rewriting Cloudflare's Git engine from Zig to TypeScript](https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos/#rewriting-our-git-engine-from-zig-to-typescript) — The Zig/WASM engine existed to fit Durable Objects' 128 MB memory; streaming pushes into SQLite made memory depend on one object, so a TypeScript engine could replace it behind a feature flag with no migration.
- [Recalculating how we use WebAssembly](https://sarah.dev/blog/recalculating-how-we-use-webassembly/) — Argues that AI has removed much of WebAssembly's toolchain and binding friction while raising demand for portable sandboxes, making Wasm a good fit for plugins, edge compute and agent-written code, with defence in depth still needed.
- [The web is more than enough (Paul Ford)](https://ftrain.com/aboard-the-web-is-more-than-enough) — Paul Ford argues the browser is now a cheap, powerful app platform that lets individuals build things like an office suite or a multiplayer 3D game, which could weaken app stores and is a mixed blessing for professional developers.
- [Building a React app inside a 2 million line Ember app](https://fin.ai/blog/building-the-react-future-inside-the-ember-app) — Intercom's Fin team moved a roughly 2-million-line Ember app toward React without pausing product work: they defined the React end state first, embedded whole React pages as a "React Island" with a small event bridge, and later used AI agents.
- [How Ramp made its CI 3x faster with Bun](https://glass.ramp.com/news/how-we-made-our-ci-3x-faster) — Replaced oxfmt, oxlint, `tsc` and Vitest with Bun built-ins, balanced shards by file timing, ran only diff-reachable tests, patched jsdom style lookups, cleared the DB in one statement and parallelised the pipeline.
- [Is Google Tag Manager slowing down your site?](https://calendar.perfplanet.com/2026/is-google-tag-manager-slowing-down-your-website/) — Even loaded async, GTM's script ties up the main thread and can lengthen INP; the author blames poorly governed containers and weak developer-analyst teamwork, and reports 4 to 20% more good pageviews after optimisation.
- [Why we made TSDoc (and how)](https://www.youtube.com/watch?v=sHtlMHSTwl0) — 19-minute talk on designing a doc comment standard for TypeScript. (not read: failed)
- [How I made Immer 2x faster](https://www.youtube.com/watch?v=57BCzwEHIfU) — 33-minute talk on profiling the Immer library. (not read: failed)
- [Proofs for free](https://elm-lang.org/news/proofs-for-free) — Why Elm can rule out bug classes that JS/TS can't. (not read: failed)
- [Why we moved Kody from Remix 3 to TanStack Start](https://kody.codes/blog/why-we-moved-kody-from-remix-3-to-tanstack-start) — The team left Remix 3 after months building its own client-side router and fighting stale data after mutations, moving to TanStack Start, Router and Query; server startup, TTFB and Lighthouse improved while client JS size was mixed.

### Elsewhere

- [Cloudflare cf CLI 1.0](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) — cf 1.0 is GA as the default Cloudflare CLI, with over 2,900 commands generated from the API, typed config in `cloudflare.config.ts`, Vite-based build and deploy, and a migration command for Wrangler projects.
- [Chrome CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) — Chrome's roundup of 33 web UI features shipped in 2026, including `focusgroup` keyboard navigation, scroll-triggered animations, `contrast-color()` and HTML-in-Canvas.
- [npm ending 2FA-bypass direct publishing](https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/) — From 28 February 2027, granular tokens that bypass 2FA can't publish directly and are expired; use trusted publishing from CI or staged publishing with maintainer 2FA approval.
- [npm trusted publishers](https://docs.npmjs.com/trusted-publishers) — npm docs for publishing from GitHub Actions, GitLab CI/CD or CircleCI with OIDC, so each publish uses short-lived, workflow-specific credentials instead of stored write tokens.
- [npm staged publishing](https://docs.npmjs.com/staged-publishing) — npm docs for a gated release where a package waits in a holding area until a maintainer approves it with 2FA; a new package shows only a placeholder version until then.
- [Evolving a coding font for astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) — Andrew Healey built Astigmo, a 538-glyph personal coding font, by modelling his astigmatic blur as a near-vertical streak and using a small neural network and an evolutionary loop to tune glyphs for legibility.

## Packages and tools

- [vite](https://www.npmjs.com/package/vite) — Frontend build tool, now the most used in State of JS. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Long-time leading bundler, now second in usage. · area: build-tooling
- [rolldown](https://www.npmjs.com/package/rolldown) — Rust bundler; 1.5 claims 13 to 20% faster CLI builds. · area: build-tooling
- [Bun](https://bun.com/) — JavaScript runtime and toolkit; built-in formatter, linter, typecheck and test runner replaced four tools at Ramp; 1.5 is due. · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 13 alpha defaults to a global virtual store and ships as a native binary. · area: build-tooling
- [hono](https://www.npmjs.com/package/hono) — Multi-runtime web framework; 5.0.3 and 4.13.27 fix middleware and validation security issues. · area: web-frameworks
- [Node.js 27 alpha](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.3.0) — Text imports no longer need a flag. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 10.17 respects suppressions in `--fix`. · area: build-tooling
- [astro](https://www.npmjs.com/package/astro) — Content-site framework; 7.5 adds portable build output. · area: frontend-ui
- [@playwright/test](https://www.npmjs.com/package/@playwright/test) — Browser testing; 1.66 adds retries by error message, `locateOnlyVisible` and MP4 recording without FFmpeg. · area: testing
- [tear](https://github.com/anomalyco/tear) — Finds race conditions by running user actions in thousands of orders and shrinking failures. · area: testing
- [TUI SDK](https://tui-sdk.dev/) — Vercel Labs experiment for TypeScript terminal apps compiled to native via scriptc. · area: cli-terminal
- [scriptc](https://scriptc.dev/) — Compiles TypeScript apps to small native executables. · area: build-tooling
- [ibex](https://github.com/expo/ibex) — Expo's JIT-less TypeScript VM that shares data directly with Rust. · area: runtime
- [jasy](https://jasy.dev/) — Generates PDFs and EN 16931 e-invoices from TypeScript descriptions. · area: utilities
- [fast-justify](https://github.com/aidenybai/fast-justify) — TeX-style paragraph justification for the web. · area: frontend-ui
- [highlight.js](https://www.npmjs.com/package/highlight.js) — Syntax highlighter; 11.13 adds grammars and ReDoS hardening. · area: frontend-ui
- [vue-echarts](https://www.npmjs.com/package/vue-echarts) — Vue component for Apache ECharts; 8.4 speeds large-dataset updates. · area: frontend-ui
- [frappe-gantt](https://www.npmjs.com/package/frappe-gantt) — Interactive Gantt chart library, 1.4. · area: frontend-ui
- [immer](https://github.com/immerjs/immer) — Immutable state library made 2x faster through profiling. · area: utilities
- [Zed](https://zed.dev/) — Code editor, now #2 in State of JS. · area: utilities
- [TanStack Start](https://tanstack.com/start/latest) — Full-stack React framework with top "want to try" score. · area: web-frameworks

## Worth learning next

- Move any npm publishing CI to trusted publishing (OIDC) before 28 February 2027.
- Try Bun's built-in test runner and typecheck on a Node.js service's CI and measure the speed-up against Vitest.

## Source

- Issue on the web: https://javascriptweekly.com/issues/815
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27b42b55354f9b)
