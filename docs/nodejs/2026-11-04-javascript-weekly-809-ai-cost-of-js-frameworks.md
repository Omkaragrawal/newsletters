---
title: "JavaScript Weekly #809: What Claude spends building with 12 JavaScript stacks"
source: "JavaScript Weekly"
date: 2026-11-04
topic: nodejs
tags: [javascript-weekly, coding-agents, supply-chain-security, node-releases, npm]
link: "https://javascriptweekly.com/issues/809"
gmail_thread: "1a1a2b7efd22ff46"
---

## Summary

The lead covers an experiment where Claude built the same app five times in each of twelve JavaScript stacks: AI build costs overlapped for most framework pairs, but shipped JavaScript varied hugely (0 KB for Astro up to 115-142 KB for React Router, TanStack Start and Next.js). The issue also notes Node.js 27's first-ever alpha under the new release process and Node 26 becoming LTS. Supply-chain items stand out for backend work: release cooldowns, npm typosquat filtering, Dependabot missing bun.lock, and GitHub blocking pull_request_target by default.

## Key takeaways

- "Framework X is better for agents" claims mostly did not hold on cost; output bundle size was the real differentiator.
- Node 26 is now the "Lithium" LTS line; Node 27 starts a new process where every line spends six months in alpha before Current, and Node moves to one major release a year with every line reaching LTS.
- A one-week install cooldown for new package versions blocks many hijacks, which are often caught within hours.
- GitHub's dependency graph does not parse bun.lock, so Dependabot only sees direct dependencies in Bun projects.
- GitHub Actions blocks pull_request_target by default in public repos from December 2 (brownouts on Nov 9 and 16).
- npm's typosquatting filter rejects new names within a small edit distance of popular packages, so short names can be refused for no clear reason.
- Releases: Vitest 5.1 (--since-last-run), Rspack 2.3 (5-20% faster builds), Postgres.js 4.0 (rewrite, ESM-only), Temporal API in Cloudflare Workers.

## Links

### Lead story

- [The AI Cost of JavaScript Frameworks](https://nolanlawson.com/2026/10/28/the-ai-cost-of-javascript-frameworks/) — Nolan Lawson measures rather than guesses: an agent built the same PokéAPI app in twelve stacks, Hono plus htmx came out cheapest (about $2.67 a run) and Angular dearest (about $4.97), and Lighthouse scores barely differed while shipped JavaScript and blocking time varied a lot.
- [Sixty of Sixty-Six Cost Ranges Overlap](https://gautamparab.com/writing/sixty-of-sixty-six-ranges-overlap/) — Gautam Parab re-reads Nolan's data and finds that cost ranges overlap for nearly every framework pair, so cost differences are mostly agent noise, while JavaScript bytes (0 KiB for Astro to 142 KiB for Next.js) separate the frameworks clearly.
- [agent-framework-benchmark](https://github.com/nolanlawson/agent-framework-benchmark) — The benchmark repo: a script runs a coding agent in isolated Podman containers to build the same Pokédex app per framework, records tokens and time, runs Lighthouse, and writes a report.
- [Why Is This Fingerprinting Script 'Creating Bioweapons'?](https://nullpt.rs/fingerprinting-bioweapons) — After crawling 10,000 sites for canvas fingerprinting code, the author found an anti-bot script, traced to a Russian anti-DDoS service, that names functions after taboo topics and hides prompts meant to make LLMs refuse to analyse it.
- [fingerprint.garden](https://fingerprint.garden/) — An index of captured canvas fingerprinting renders, source artifacts and classifier evidence, grouped by fraud and bot-detection vendor.
- [Canvas Fingerprinting (BrowserLeaks)](https://browserleaks.com/canvas) — A test page that shows how canvas rendering differences between browsers and systems produce a trackable signature, with example code and notes on defences.

### In brief

- [Generating strings without parentheses in JavaScript](https://blog.ikaes.de/generating-strings-without-parentheses-in-javascript/) — Bartosz abuses `Error` objects, `prepareStackTrace` and overridden `toString` methods to build arbitrary strings, and then run code via `eval`, with no parentheses or quotes.
- [Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) — GitHub's annual report: 17.9 billion pushes, 225 million developers, over 40% of PRs starting from an agent, and TypeScript the top language by contributors.
- [pull_request_target blocked by default December 2](https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2) — GitHub Actions will refuse `pull_request_target` events in public repos unless an event policy allows them, with brownouts on November 9 and 16; GitHub Enterprise Server is not affected.
- [Cloudflare Workers compatibility flags: Temporal API](https://developers.cloudflare.com/workers/configuration/compatibility-flags/#enable-the-temporal-api) — The Workers docs page on compatibility flags, set through Wrangler, the dashboard or the API, which now lists a `temporal` flag to turn on the native Temporal API.

### Releases

- [Node.js v27.0.0 alpha](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.0.0) — The first alpha release in Node's history, under the new release process.
- [Node.js v26.13.0 (LTS)](https://nodejs.org/en/blog/release/v26.13.0) — Node 26 moves to LTS under the codename Lithium.
- [Node.js release schedule](https://nodejs.org/en/about/previous-releases) — Node's release page explains the Current and LTS phases and says that from Node 27 there will be one major release a year, each of which eventually becomes LTS.
- [Vitest 5.1](https://vitest.dev/blog/vitest-5-1) — Adds `--since-last-run` to rerun only affected tests, interactive snapshot review, Trace View on by default and faster browser-mode mocking.
- [Rspack 2.3](https://rspack.rs/blog/announcing-2-3) — Adopts the SWC Next parser for builds up to about 20% faster with lower memory, plus an experimental cache, loader caching and CSS improvements.
- [SWC Next](https://github.com/swc-project/swc-next) — A from-scratch Rust rewrite of SWC built on a flat ESTree-style syntax tree, intended to become SWC's next major version.
- [Leaflet 2.0 Beta 1](https://github.com/Leaflet/Leaflet/releases/tag/v2.0.0-beta.1) — The first beta of Leaflet's first major release in a decade, now tree-shakeable, with TypeScript types and no default export.
- [Effect 4.1](https://effect.website/blog/releases/effect/41) — Adds `effect/crypto` modules for hashing, encryption, signing and keys, an experimental Glob module, a streaming CSV module, and RFC 9457 problem details in `HttpApi`.
- [pnpm 12.17](https://pnpm.io/blog/releases/12.17.0) — A minor release of the package manager.
- [ESLint 10.14.0](https://eslint.org/blog/2026/10/eslint-v10.14.0-released/) — A minor release of the linter.
- [Nuxt DevTools v4](https://nuxt.com/blog/devtools-v4) — Rebuilt on Devframe and Vite DevTools so the full Vue DevTools and shared tooling work inside Nuxt, with a compatibility shim and a migration guide for module authors.

### Articles and videos

- [No, npm, 'estee' is not a typo of 'testem'](https://smoores.dev/post/no_npm_estee_is_not_a_typo/) — Shane Friedman's package name was refused by npm's typosquatting check, which appears to block names within a small edit distance of popular packages, and he argues the rule is far too broad.
- [Levenshtein distance](https://en.wikipedia.org/wiki/Levenshtein_distance) — Wikipedia's explanation of the edit-distance metric: the fewest single-character insertions, deletions or substitutions needed to turn one string into another.
- [How We Made clarity.js 4.5% Smaller](https://clarity.microsoft.com/blog/how-we-made-clarity-js-smaller/) — Microsoft let an agent run size experiments and cut 1,257 gzipped bytes; dropping namespace imports saved the most, while extracting small helpers made gzip output larger because it removed repetition.
- [Nothing Installs at Our Company Until It's a Week Old](https://brunoj.com/nothing-installs-at-our-company-until-its-a-week-old/) — Bruno Jurković describes a proxy that hides npm and PyPI versions younger than seven days, why a week catches most hijacks, what it broke, and cooldown settings for npm, pnpm, Yarn, Bun, uv and pip.
- [Design Systems Should Be Fast by Default](https://denodell.com/blog/design-systems-should-be-fast-by-default) — Den Odell times large selects and checkbox lists in popular design systems, fixes the slow ones and argues for performance tests treated like accessibility tests.
- [The Bun Dependabot Gap](https://charpeni.com/blog/the-bun-dependabot-gap-dependabot-alerts-dont-see-bun-lock) — Because GitHub's dependency graph ignores `bun.lock`, Dependabot only alerts on direct dependencies in Bun projects; the fix is `bun-lock-submission`, which sends the full tree through GitHub's dependency submission API.
- [How Hard Is It to Check for Whitespace?](https://serce.me/posts/2026-10-30-how-hard-is-it-to-check-for-whitespace) — Sergey Tselovalnikov walks through Unicode whitespace, how Java, Python and JavaScript disagree on it, and how Guava uses a perfect hash for a fast check.
- [A Proposal: How to Hire Junior Engineers in the Age of AI](https://seldo.com/posts/a-proposal-how-to-hire-junior-engineers-in-the-age-of-ai) — Laurie Voss says coding interviews no longer test the job and proposes giving candidates one LLM playing a customer and another to build with, then judging product sense.
- [How to Make postMessage Type-Safe in Under 350 Bytes](https://evilmartians.com/chronicles/how-to-make-postmessage-type-safe-in-under-350-bytes) — Evil Martians introduce `typed-channel`, a tiny library for typed messages and cancellable requests between workers, iframes, tabs and event buses.
- [The Web Can't Afford a JavaScript Runtime Monoculture](https://redmonk.com/kholterhoff/2026/10/27/js-runtime-monoculture/) — Kate Holterhoff argues that after Deno's exit the web risks depending on too few runtimes, and compares the danger to the IE6 era.

### Code and tools

- [Handwired: Compile Regular JavaScript into a Neural Net](https://chenglou.me/handwired/) — Cheng Lou turns ordinary JavaScript into an exact, differentiable network of ReLUs and matrix multiplies that runs in the browser, with demos including a mini desktop OS, a trainable gallery and a WebGPU JSON search.
- [Pretext](https://chenglou.me/pretext/) — Cheng Lou's pure TypeScript library for measuring and laying out multiline text.
- [x18n](https://x18n.dev/) — Anthony Fu's i18n checker that reads locale files, finds where keys are used and reports missing, unused and broken keys through a CLI, language server, VS Code extension, UI and MCP tools, with migration from i18n-ally.
- [i18n-ally](https://github.com/lokalise/i18n-ally) — The VS Code extension, now maintained by Lokalise, for managing translation files and spotting missing translations across Vue, React, Angular and others.
- [djs: A New 'Suspend Anywhere' JavaScript Engine](https://github.com/earendil-works/djs) — Armin Ronacher's compact `no_std` Rust JavaScript and TypeScript engine for WebAssembly that can pause and resume almost anywhere and snapshot its whole VM, passing nearly all active test262 tests.
- [Flask](https://flask.palletsprojects.com/en/stable/) — Documentation for the lightweight Python WSGI web framework that Armin Ronacher created.
- [webframe](https://github.com/tractordev/webframe) — A single binary that loads a page in the OS's hidden web view and wires it to the terminal: console output to stdout, exceptions to stderr and JavaScript from stdin.
- [phoria2](https://kevs3d.co.uk/phoria2/) — Kevin Roast's dependency-free WebGL 2 library for 3D charts, dashboards and scenes, with PBR materials, live demos and an MIT licence.
- [Shiki](https://shiki.style/) — The TextMate-grammar syntax highlighter that runs anywhere JavaScript runs and needs no client runtime; 4.6 speeds up decorations and compresses its Oniguruma WASM.
- [Preact 11.1](https://github.com/preactjs/preact/releases/tag/11.1.0) — Adds a `preact/compat/compiler-runtime` entry point so React Compiler output runs on Preact.
- [Postgres.js 4.0](https://github.com/porsager/postgres/releases/tag/v4.0.0) — A rewrite of the Postgres client for Node, Bun and Cloudflare Workers that is now ESM-only.

### Elsewhere in the ecosystem

- [HTML-in-Canvas demos](https://chrome.dev/html-in-canvas/) — A gallery of demos that draw interactive DOM into canvases through `layoutsubtree`, from a 3D billboard to text, video and D3 tests, built with Three.js, PixiJS and Babylon.js. Chrome's announcement post for the feature is linked from the issue.
- [CheerpJ 5.0](https://labs.leaningtech.com/blog/cheerpj-5.0) — Brings Java 21 and 25 and a full OpenJDK to the browser through WebAssembly, and previews an experimental WasmGC engine.
- [The October inflection point for vibe game development](https://simonwillison.net/2026/Oct/28/vibe-game-development/) — Simon Willison builds four browser games with coding agents (Tree Appreciator, Emberwick, Battle Drones and Pumpkin Farmer) and argues October was when agents got good enough to make playable games.
- [Game Off 2026: The theme is SHIFT](https://github.blog/open-source/gaming/game-off-2026-the-theme-is-shift/) — GitHub's 14th annual game jam runs through November with the theme SHIFT; entries are due December 1 and voting runs to January 1, 2027.
- [Game Off 2026 on itch.io](https://itch.io/jam/game-off-2026) — The jam's itch.io page, where entries are submitted and rated on gameplay, graphics, innovation and other categories.

## Packages and tools

- [astro](https://www.npmjs.com/package/astro) — Content-focused web framework; shipped 0 KB of client JavaScript in Nolan Lawson's agent benchmark. · area: web-frameworks
- [hono](https://www.npmjs.com/package/hono) — Web-standards server framework; with htmx, the cheapest stack for an agent to build in the benchmark. · area: web-frameworks
- [htmx.org](https://www.npmjs.com/package/htmx.org) — HTML-driven interactivity library, paired with Hono in the benchmark. · area: frontend-ui
- [@sveltejs/kit](https://www.npmjs.com/package/@sveltejs/kit) — SvelteKit app framework; median 36 KB of JavaScript in the benchmark. · area: web-frameworks
- [react-router](https://www.npmjs.com/package/react-router) — React routing and framework; in the 115 to 142 KB group in the benchmark. · area: web-frameworks
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack React framework; in the heavier JavaScript group in the benchmark. · area: web-frameworks
- [next](https://www.npmjs.com/package/next) — React framework; the largest client JavaScript (about 142 KB) in the benchmark. · area: web-frameworks
- [agent-framework-benchmark](https://github.com/nolanlawson/agent-framework-benchmark) — Harness that measures an agent's tokens and time to build the same app per framework, plus Lighthouse results. · area: ai-llm
- [Node.js](https://nodejs.org/) — v26.13.0 makes Node 26 the Lithium LTS line; v27.0.0 is the first alpha under the new yearly release process. · area: runtime
- [Cloudflare Workers](https://developers.cloudflare.com/workers/) — Serverless runtime; now supports the Temporal API natively behind a `temporal` compatibility flag. · area: runtime
- [vitest](https://www.npmjs.com/package/vitest) — Vite-native test runner; 5.1 adds `--since-last-run` and interactive snapshot review. · area: testing
- [@rspack/core](https://www.npmjs.com/package/@rspack/core) — Rust bundler with a webpack API; 2.3 adopts SWC Next for 5 to 20% faster builds and less memory. · area: build-tooling
- [SWC Next](https://github.com/swc-project/swc-next) — From-scratch Rust rewrite of SWC with a flat ESTree-style AST and a new parser. · area: build-tooling
- [leaflet](https://www.npmjs.com/package/leaflet) — Interactive maps library; 2.0 beta 1 is tree-shakeable, typed and drops the default export. · area: frontend-ui
- [effect](https://www.npmjs.com/package/effect) — Standard library for production TypeScript; 4.1 adds crypto, glob, streaming CSV and HTTP problem details. · area: utilities
- [pnpm](https://www.npmjs.com/package/pnpm) — Fast, disk-efficient package manager; 12.17 released. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 10.14.0 released. · area: build-tooling
- [@nuxt/devtools](https://www.npmjs.com/package/@nuxt/devtools) — Nuxt DevTools; v4 is rebuilt on Devframe and Vite DevTools. · area: frontend-ui
- [bun-lock-submission](https://www.npmjs.com/package/bun-lock-submission) — Submits `bun.lock` dependencies to GitHub's dependency graph so Dependabot sees transitive packages. · area: security
- [typed-channel](https://www.npmjs.com/package/typed-channel) — About 350-byte library for typed `postMessage` messages and cancellable requests. · area: utilities
- [Handwired](https://chenglou.me/handwired/) — Compiler from plain JavaScript to an exact, differentiable neural net that runs in the browser. · area: ai-llm
- [@chenglou/pretext](https://www.npmjs.com/package/@chenglou/pretext) — DOM-free multiline text measurement and layout. · area: frontend-ui
- [x18n](https://x18n.dev/) — Framework-agnostic i18n linter and maintainer for locale files, successor to i18n-ally. · area: cli-terminal
- [i18n-ally](https://github.com/lokalise/i18n-ally) — VS Code extension for managing translations. · area: utilities
- [djs](https://github.com/earendil-works/djs) — Suspend-anywhere JavaScript engine in Rust for WebAssembly with VM snapshots. · area: runtime
- [webframe](https://github.com/tractordev/webframe) — Runs a web page in a hidden system web view like a command-line program. · area: cli-terminal
- [phoria2](https://www.npmjs.com/package/phoria2) — Small, dependency-free WebGL 2 library for 3D charts and scenes. · area: frontend-ui
- [shiki](https://www.npmjs.com/package/shiki) — TextMate-grammar syntax highlighter; 4.6 has faster decorations and a compressed Oniguruma WASM. · area: frontend-ui
- [preact](https://www.npmjs.com/package/preact) — 4 KB React-compatible library; 11.1 adds a React Compiler runtime entry point. · area: frontend-ui
- [postgres](https://www.npmjs.com/package/postgres) — Postgres.js client for Node, Bun and Workers; 4.0 is a rewrite and ESM-only. · area: databases-orms
- [CheerpJ](https://labs.leaningtech.com/blog/cheerpj-5.0) — Java runtime for the browser via WebAssembly; 5.0 adds Java 21 and 25, a full OpenJDK and a WasmGC engine preview. · area: runtime

## Worth learning next

- Configure a minimum release age / cooldown in your package manager and CI for Node.js services.
- Plan the upgrade path for services onto Node 26 LTS and track the alpha/Current cadence.

## Source

- Issue on the web: https://javascriptweekly.com/issues/809
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a2b7efd22ff46)
