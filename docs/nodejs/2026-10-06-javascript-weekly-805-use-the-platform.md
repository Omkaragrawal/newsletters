---
title: "Why don't more developers 'use the platform'?"
source: "JavaScript Weekly"
date: 2026-10-06
topic: nodejs
tags: [javascript-weekly, nodejs, http-clients, frameworks, open-source-maintenance, coding-agents]
link: "https://javascriptweekly.com/issues/805"
gmail_thread: "1a1124d64d75444a"
---

## Summary

JavaScript Weekly #805 leads with Nolan Lawson asking why developers rebuild what browsers already provide, then covers Preact 11, Nuxt 4.6's server-agnostic direction, Sindre Sorhus closing outside pull requests over AI spam, npm staged publishing for new packages, and releases including Remix 3.0, Effect 4.0, SvelteKit 3 and TanStack Charts 1.0. Backend-relevant articles include a test of 11 HTTP resilience libraries, Booking.com's 38% Node.js cost cut, a Deno-to-Node move and Netlify's 5x faster edge functions. Sponsor items are left out.

## Key takeaways

- Five of eleven fetch wrappers tested still attempt retries after the request was aborted: check that your HTTP client honours `AbortSignal` during backoff, not just during the active request.
- Booking.com cut a Node.js service's cost by 38% by moving from PM2 to Platformatic Watt's worker threads and reworking load balancing and worker configuration.
- npm staged publishing can now create brand-new packages, so automated release workflows no longer need a manual first publish.
- Open-source maintainers are restricting contributions: Sindre Sorhus disabled outside PRs over AI contribution spam, and SWC now limits PRs to trusted contributors.
- Effect 4.0 is a rewrite with 5x smaller minimal bundles and 86% less memory per concurrent task, for resource management, concurrency, retries and typed errors.
- Netlify cut edge function invocation latency about 5x by moving from hosted V8 isolates to Unikraft microVMs on its own edge.
- Pi 1.0, a minimal Node.js coding agent, adds MCP support, with an experimental Pi Durable runtime for long-running, resilient agent flows.

## Links

### Lead stories

- [Why don't more developers 'use the platform'?](https://nolanlawson.com/2026/10/03/why-dont-more-developers-use-the-platform/) — Nolan Lawson, usually on the web platform's side, looks at why developers keep rebuilding what browsers already offer. (not read: from issue text)
- [Hacker News discussion](https://news.ycombinator.com/item?id=49950554) — The large thread on Lawson's post, where many argue native controls and APIs are too limited or awkward to rely on. (not read: from issue text)
- [Preact 11 released](https://preactjs.com/blog/preact-11/) — Six years in the making: improved hydration, automatic ref forwarding and an ESM-only package. (not read: from issue text)
- [The road to Preact 11](https://github.com/preactjs/preact/issues/2621) — The long-running GitHub issue tracking Preact 11's development. (not read: from issue text)
- [Preact 11 upgrade guide](https://preactjs.com/guide/v11/upgrade-guide/) — The changes to handle when upgrading. (not read: from issue text)
- [Nuxt 4.6](https://nuxt.com/blog/v4-6) — The Vue full-stack framework's server layer no longer requires Nitro (pure Vite server builds are experimental), plus built-in sessions, Vue Vapor support and a new CLI. (not read: from issue text)
- [Nuxt CLI 4.0](https://github.com/nuxt/cli/releases/tag/v4.0.0) — Release notes for the new Nuxt CLI. (not read: from issue text)

### In brief

- [Sindre Sorhus disables outside pull requests](https://bsky.app/profile/sindresorhus.com/post/3mwtgzhv7uk2t) — The maintainer stops accepting external PRs because of AI contribution spam but keeps maintaining his projects. (not read: from issue text)
- [SWC restricts PRs](https://github.com/swc-project/swc/pull/12463) — SWC now limits pull requests to trusted contributors. (not read: from issue text)
- [JavaScript Framework Benchmark](https://krausest.github.io/js-framework-benchmark/) — Benchmark site comparing implementations of the same app across frameworks. (not read: from issue text)
- [Framework benchmark results for Chrome 154](https://krausest.github.io/js-framework-benchmark/2026/chrome154.html) — New results covering 196 implementations, their performance and size. (not read: from issue text)
- [npm staged publishing now supports creating new packages](https://github.blog/changelog/2026-10-02-npm-staged-publishing-now-supports-creating-new-packages/) — Automated workflows no longer need a manual first publish. (not read: from issue text)

### Releases

- [Remix 3.0](https://github.com/remix-run/remix/releases/tag/remix%403.0.0) — Stable release of the rebuilt full-stack framework, which no longer requires React. (not read: from issue text)
- [Remix 3 release candidate post](https://remix.run/blog/remix-3-release-candidate) — The RC announcement with more background on Remix 3. (not read: from issue text)
- [Ink 8.0](https://github.com/vadimdemedes/ink/releases/tag/v8.0.0) — TUI renderer now requiring React 19.3, adding scroll offsets for scrollable views common in coding-agent UIs. (not read: from issue text)
- [Inferno 10](https://github.com/infernojs/inferno/releases/tag/v10.0.0) — React-like UI library that moves more work from runtime into its JSX compiler. (not read: from issue text)
- [Qwik 2.0 RC](https://next.qwik.dev/blog/qwik-2-rc/) — Release candidate of Qwik 2. (not read: from issue text)
- [pnpm 12.10](https://pnpm.io/blog/releases/12.10.0) — New pnpm release. (not read: from issue text)
- [Ember 7.3](https://blog.emberjs.com/ember-released-7-3/) — New Ember release. (not read: from issue text)
- [Video.js 10](https://videojs.org/blog/videojs-10) — New major version of the video player. (not read: from issue text)
- [ESLint 10.12](https://eslint.org/blog/2026/10/eslint-v10.12.0-released/) — New ESLint release. (not read: from issue text)

### Articles and videos

- [Getting started with Claude Code mods](https://claude.dev/blog/getting-started-with-claude-code-mods/) — Addy Osmani builds an 80-line JavaScript mod that shows a live forecast of the context window. (not read: from issue text)
- [Claude Code Mods](https://claude.com/resources/articles/claude-code-mods) — Overview of Mods, which extend Claude Code with JavaScript to watch events, change behaviour and draw custom UI. (not read: from issue text)
- [Friendship ended with Deno, now Node is my best friend](https://dbushell.com/2026/10/03/deno-to-node/) — David Bushell ports his site generator back to Node with barely any changes and explains where he thinks Deno went wrong. (not read: from issue text)
- [Built with Deno (2021)](https://dbushell.com/2021/03/12/built-with-deno/) — The author's earlier, positive post about moving to Deno. (not read: from issue text)
- [I tested 11 HTTP resilience libraries](https://blog.gaborkoos.com/posts/2026-10-04-I-Tested-11-Http-Resilience-Libraries/) — The ffetch author tests how fetch wrappers behave when aborted mid-retry; five still retry after cancellation. (not read: from issue text)
- [How Booking.com cut its Node.js service's costs by 38%](https://medium.com/booking-com-development/node-js-at-scale-rebalanced-how-we-cut-cost-by-38-62ce247a3002) — Moving from PM2 to Watt's worker threads and reworking load balancing and worker configuration. (not read: from issue text)
- [Readable regular expressions for TypeScript, inspired by Emacs](https://www.rahuljuliato.com/posts/emacs-rx-in-typescript) — Rebuilds the SemVer regex from named, composable pieces. (not read: from issue text)
- [On automatic type refinements](https://radekmie.dev/blog/on-automatic-type-refinements/) — Which `filter` callbacks let TypeScript narrow an array's type and which do not. (not read: from issue text)

### Code and tools

- [TanStack Charts 1.0](https://tanstack.com/blog/tanstack-charts-1-0) — Framework-neutral, typed, tree-shakable charting rendered with SVG or Canvas. (not read: from issue text)
- [TanStack Charts catalog](https://tanstack.com/charts/catalog) — Sample charts with code: line, bar, pie, area, heatmaps, box plots, histograms. (not read: from issue text)
- [SvelteKit 3](https://svelte.dev/blog/sveltekit-3-is-here) — A polish release with few new features; remote functions remain experimental. (not read: from issue text)
- [SvelteKit remote functions](https://svelte.dev/docs/kit/remote-functions) — Docs for the experimental remote functions feature. (not read: from issue text)
- [Migrating to SvelteKit 3](https://svelte.dev/docs/kit/migrating-to-sveltekit-3) — Migration guide; `sv migrate` handles much of it. (not read: from issue text)
- [Effect 4.0](https://effect.website/blog/releases/effect/40) — Ground-up rewrite with 5x smaller minimal bundles and 86% less memory per concurrent task. (not read: from issue text)
- [Lightpanda 1.0](https://lightpanda.io/blog/posts/lightpanda-1-0) — Headless browser written in Zig with no graphical rendering, using a fraction of Chrome's CPU and memory; drivable with Puppeteer or Playwright. (not read: from issue text)
- [PandaScript](https://lightpanda.io/docs/usage/pandascript) — Scripting Lightpanda with plain JavaScript. (not read: from issue text)
- [eslint-cssicorn 0.1](https://github.com/sindresorhus/eslint-cssicorn) — CSS-only rules moved out of eslint-plugin-unicorn into their own package. (not read: from issue text)
- [eslint-plugin-unicorn v77.0.0](https://github.com/sindresorhus/eslint-plugin-unicorn/releases/tag/v77.0.0) — The release that removed the CSS rules. (not read: from issue text)
- [pixelmatch 8.0](https://github.com/mapbox/pixelmatch) — Pixel-level image comparison that switches to a more perceptually accurate colour metric, so diff counts change. (not read: from issue text)
- [PR Comment Inbox](https://humanwhocodes.com/blog/2026/09/introducing-pr-comment-inbox/) — Nicholas Zakas's email-style inbox for GitHub review comments with threads and read state. (not read: from issue text)
- [Electron Forge 8](https://github.com/electron/forge/releases/tag/v8.0.1) — Toolkit for building, packaging and publishing Electron apps. (not read: from issue text)
- [Redux Toolkit 2.13](https://github.com/reduxjs/redux-toolkit/releases/tag/v2.13.0) — Adds TypeScript 7 support. (not read: from issue text)

### Elsewhere in the ecosystem

- [State of Devs 2026](https://2026.stateofdevs.com/en-US/) — Survey of over 5,000 developers on career security, AI use, hobbies and the workplace. (not read: from issue text)
- [Why does example.com now load JavaScript?](https://www.oliverdunk.com/2026/09/30/iana-reply) — IANA says most clients hitting the site are automated and skip JavaScript, so it saves bandwidth. (not read: from issue text)
- [example.com redesign history](https://www.debugbear.com/blog/example-dot-com-redesign-history) — More on the site's recent redesign. (not read: from issue text)
- [Netlify edge functions on Firecracker microVMs](https://www.netlify.com/blog/edge-functions-firecracker-microvms/) — How Netlify cut edge function invocation latency about 5x by moving from hosted V8 isolates to Unikraft microVMs. (not read: from issue text)
- [Pi 1.0](https://earendil.com/posts/pi-1-0/) — The minimal Node.js-based coding agent adds MCP and non-LLM model support through "Codemode". (not read: from issue text)
- [Pi Durable](https://earendil.com/posts/pi-durable/) — Experimental runtime for resilient, long-running agent flows. (not read: from issue text)

## Packages and tools

- [Ky](https://github.com/sindresorhus/ky) — Small fetch-based HTTP client with retries, one of the libraries tested on abort behaviour · area: http-networking
- [ofetch](https://github.com/unjs/ofetch) — Fetch wrapper from UnJS with retries and parsing · area: http-networking
- [Wretch](https://elbywan.github.io/wretch/) — Fluent fetch wrapper with middleware and retry support · area: http-networking
- [ffetch](https://github.com/fetch-kit/ffetch) — Fetch wrapper with timeouts and retries by the author of the resilience test · area: http-networking
- [Platformatic Watt](https://docs.platformatic.dev/docs/getting-started/quick-start) — Node.js application server running services in worker threads, used by Booking.com instead of PM2 · area: runtime
- [Effect](https://effect.website/) — TypeScript library for typed errors, concurrency, retries and resource management · area: utilities
- [Lightpanda](https://lightpanda.io/) — Lightweight headless browser for automation and scraping · area: testing
- [Preact](https://preactjs.com/) — Small React-compatible UI library, now at v11 · area: frontend-ui
- [Nuxt](https://nuxt.com/) — Full-stack Vue framework moving to a server-agnostic layer · area: web-frameworks
- [Remix](https://remix.run/) — Full-stack web framework rebuilt for 3.0 without a React requirement · area: web-frameworks
- [Ink](https://github.com/vadimdemedes/ink) — React renderer for terminal UIs · area: cli-terminal
- [TanStack Charts](https://tanstack.com/charts) — Typed, composable charting library · area: frontend-ui
- [pixelmatch](https://github.com/mapbox/pixelmatch) — Pixel-level image diffing for visual tests · area: testing
- [Pi](https://earendil.com/posts/pi-1-0/) — Minimal Node.js coding agent with MCP support · area: ai-llm

## Worth learning next

- Making retries abort-aware in Node.js (`AbortSignal.any`, cancelling backoff timers)
- Worker threads vs cluster/PM2 for CPU-bound Node.js services

## Source

- Issue on the web: https://javascriptweekly.com/issues/805
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1124d64d75444a)
