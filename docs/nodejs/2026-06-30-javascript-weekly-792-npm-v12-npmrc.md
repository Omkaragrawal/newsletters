---
title: "JavaScript Weekly #792: Will npm v12 reject your .npmrc?"
source: "JavaScript Weekly"
date: 2026-06-30
topic: nodejs
tags: [javascript, npm, deno, typescript, supply-chain, nodejs-releases]
link: "https://javascriptweekly.com/issues/792"
gmail_thread: "19f196b99450232f"
---

## Summary

A packed ecosystem issue. Deno 2.9 ships `deno desktop`, lockfile import from other package managers and roughly halved cold starts. The VS Code team reports large build-time wins from the Go-based TypeScript 7 compiler. Much of the rest is about npm: the npm 12 previews (strict `.npmrc` keys, install scripts off by default), new account lockouts for high-impact maintainers, and Drizzle's month-long publishing outage caused by an oversized packument. Node.js 26.4 adds experimental package maps.

## Key takeaways

- npm has a 100 MB cap on a package's packument (the metadata for every version); publishing snapshot or dev builds to the public registry can fill it, and old versions can't be self-deleted after 72 hours, so keep prereleases on a separate registry and watch packument size.
- npm 12 previews hard-error on unrecognised `.npmrc` keys; a revert was announced after pushback, but test your `.npmrc` (and any pnpm-only keys in it) against the prerelease now.
- Turning off install scripts by default (npm 12) closes one supply-chain path only: payloads can move into code that runs on `import`, so pair it with Node's permission model, sandboxing and egress controls.
- npm now puts the most popular maintainers' accounts into a 72-hour read-only mode after an email change or 2FA recovery code use; publishing and token changes pause, installs keep working.
- TypeScript 7 (Go port, RC) cut VS Code's type-check from 36 s to 5 s and `npm run watch` from about 80 s to about 20 s.
- Deno 2.9 roughly halves startup (34 ms to 17 ms), targets Node.js 26 compatibility, can seed `deno.lock` from npm, pnpm, Yarn or Bun lockfiles, and enforces a 24-hour minimum dependency age by default.
- Node.js 26.4 adds experimental package maps (resolve packages from a static JSON file instead of walking `node_modules`), a minimal `node:vfs`, caller-supplied buffers for `fs.readFile()` and more keep-alive knobs in `net.setKeepAlive`.

## Links

### Top stories

- [Deno 2.9](https://deno.com/blog/v2.9) — Introduces experimental `deno desktop`, which packages web-stack apps into native single binaries (OS webview by default, bundled Chromium optional). Startup falls from about 34 ms to 17 ms, peak memory under load drops 2 to 3 times, lockfiles can be seeded from other package managers, and a 24-hour minimum dependency age is on by default.
- [Iterating faster on VS Code with TypeScript 7](https://code.visualstudio.com/blogs/2026/06/26/iterating-faster-with-ts-7) — The VS Code team moved to the Go-based compiler step by step over about six months while filing bugs upstream. Type-checking went from 36 s to 5 s, watch mode from about 80 s to just over 20 s, and loading the project in the editor from nearly a minute to about 10 s.
- [Announcing TypeScript 7.0 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-rc/) — Release candidate of the Go-native TypeScript compiler. (not read: fetch limit)

### In brief

- [npm 12.0.0-pre.2](https://github.com/npm/cli/releases/tag/v12.0.0-pre.2) — Second preview of npm 12, worth testing before the final release. (not read: fetch limit)
- [npm 12 hard-errors on unrecognised .npmrc keys](https://github.com/npm/cli/issues/9699) — Argues that failing on unknown keys causes churn, silently dropped settings and friction with other package managers that share `.npmrc`; a maintainer announced a revert of the change in a follow-up PR.
- [npm preventive account protection for high-impact accounts](https://github.blog/changelog/2026-06-25-npm-adds-preventive-account-protection-for-high-impact-accounts/) — Maintainers of the most-used packages go read-only for 72 hours after an email change or 2FA recovery code use, and the old email is alerted; installs still work, but publishing, token and org edits pause until access returns automatically.
- [What's new in Svelte: July 2026](https://svelte.dev/blog/whats-new-in-svelte-july-2026) — The Svelte team's monthly roundup of releases. (not read: fetch limit)
- [Rich Harris on AI and Svelte (video)](https://www.youtube.com/watch?v=SKjXE_wfdDY) — Interview with Svelte's creator about working with AI. (not read: failed)

### Releases

- [AI SDK 7](https://vercel.com/blog/ai-sdk-7) — New major version of Vercel's provider-agnostic SDK for building on AI models. (not read: fetch limit)
- [Node.js 26.4.0 (Current)](https://nodejs.org/en/blog/release/v26.4.0) — Adds package maps in the module loader, a minimal `node:vfs` subsystem, caller-supplied buffers for `fs.readFile()`, `TCP_KEEPINTVL`/`TCP_KEEPCNT` in `net.setKeepAlive`, TLS certificate compression, and `closeIdleConnections` now also closing pre-request sockets.
- [Node.js package maps docs](https://nodejs.org/api/packages.html#package-maps) — Reference for the experimental feature that resolves packages from a static JSON map. (not read: fetch limit)
- [Formisch v1 RC](https://formisch.dev/blog/formisch-v1-release-candidate/) — Release candidate of a schema-first, headless, type-safe form state library. (not read: fetch limit)
- [Prettier 3.9](https://prettier.io/blog/2026/06/27/3.9.0) — New Prettier minor release. (not read: fetch limit)
- [Rspack 2.1](https://rspack.rs/blog/announcing-2-1) — New minor of the Rust-based webpack-compatible bundler. (not read: fetch limit)
- [Electron 43](https://github.com/electron/electron/releases/tag/v43.0.0) — New Electron major. (not read: fetch limit)
- [ESLint 10.6](https://eslint.org/blog/2026/06/eslint-v10.6.0-released/) — New ESLint minor release. (not read: fetch limit)
- [pnpm 11.9](https://pnpm.io/blog/releases/11.9) — New pnpm minor release. (not read: fetch limit)

### Articles and videos

- [Why Drizzle couldn't publish new releases on npm for a month](https://www.vlt.io/blog/packument-size-limits) — Drizzle hit npm's 100 MB packument limit because each release added about 131 KB of metadata and automatic snapshot builds piled up; since versions older than 72 hours can't be deleted by the owner, npm support had to prune them. Advice: don't publish dev/snapshot builds to the public registry, use another registry for them, and monitor packument size.
- [Drizzle ORM](https://orm.drizzle.team/) — The TypeScript ORM affected by the outage. (not read: fetch limit)
- [The shifting line between CSS states and JavaScript events](https://css-tricks.com/css-states-and-javascript-events/) — Tours the CSS pseudo-classes that can replace JS event listeners and the experimental event-trigger syntax. (not read: fetch limit)
- [Blocking install scripts is not a silver bullet](https://nodesource.com/blog/npm-v12-install-scripts-not-a-silver-bullet) — Welcomes npm 12's default of not running install scripts, but notes attackers can move payloads into module code that runs at import time, so the runtime also needs constraints: Node's permission model, sandboxing and network egress controls.
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — GitHub's announcement of the npm 12 breaking changes, including install scripts off by default. (not read: fetch limit)
- [Moving Linear from styled-components to StyleX](https://www.skovhus.dev/blog/moving-linear-from-styled-components-to-stylex) — Linear's move off runtime CSS-in-JS gave about 30% faster renders on page navigation. (not read: fetch limit)
- [How Tanner Linsley built TanStack to outlive him (video)](https://www.youtube.com/watch?v=rCJ9OdNdigQ) — A 15-minute interview with TanStack's creator about building a lasting open-source project. (not read: failed)
- [Benchmarking 5 WebSocket servers for Node.js](https://evilmartians.com/chronicles/choose-your-fighter-benchmarking-5-websocket-servers-for-nodejs) — Evil Martians compare five Node.js WebSocket server options under load. (not read: fetch limit)
- [Handling mutations with TanStack Query for Vue](https://www.telerik.com/blogs/handling-mutations-tanstack-query-vue) — Tutorial on mutations with TanStack Query in Vue. (not read: fetch limit)
- [Parsing arbitrary dates in strings with Chrono and a web component](https://www.raymondcamden.com/2026/06/24/parsing-arbitrary-dates-in-strings-with-chrono-and-a-web-component) — Uses the Chrono natural-language date parser inside a web component. (not read: fetch limit)

### Code and tools

- [Introducing Nub](https://nubjs.com/blog/introducing-nub) — A Rust CLI from Zod's creator that augments stock Node.js instead of replacing it: TypeScript/JSX/decorators without a build step, a faster script runner and bin runner, a dependency-graph-aware watcher, a pnpm-compatible package manager and Node version management, with no Nub-specific APIs.
- [Nub v0.2.0 release](https://github.com/nubjs/nub/releases/tag/v0.2.0) — Release that adds a web-standard Worker. (not read: fetch limit)
- [Gea](https://geajs.com/) — Compiler-first reactive UI framework: no VDOM, JSX compiled to string templates, proxy stores and targeted DOM patches for very small bundles. (not read: fetch limit)
- [Gea: compile to almost nothing](https://github.com/dashersw/gea#compile-to-almost-nothing) — The README section on its build-size approach. (not read: fetch limit)
- [qr-code 2.0](https://github.com/educastellano/qr-code) — A long-lived QR-code web component, modernised and now ESM only. (not read: fetch limit)
- [qr-code live demo](https://educastellano.github.io/qr-code/demo/) — Demo page for the component. (not read: fetch limit)
- [spartan/ui 1.0](https://spartan.ng/) — shadcn/ui-style copy-paste UI primitives for Angular. (not read: fetch limit)
- [Wakaru 1.6](https://github.com/pionxzh/wakaru/releases/tag/v1.6.0) — JavaScript decompiler and bundle splitter with more source-like output from bundled React apps. (not read: fetch limit)
- [TurboRes 1.0](https://github.com/Vanilagy/turbores) — Zig/WASM Apple ProRes video decoder for JavaScript environments. (not read: fetch limit)
- [ngx-charts 24.0](https://github.com/swimlane/ngx-charts) — Declarative charting framework for Angular. (not read: fetch limit)
- [GopherJS 1.21.0](https://github.com/gopherjs/gopherjs/releases/tag/v1.21.0) — Go-to-JavaScript transpiler now supporting Go up to 1.21.13. (not read: fetch limit)
- [whatwg-url 17.0](https://github.com/jsdom/whatwg-url) — JavaScript implementation of the WHATWG URL Standard. (not read: fetch limit)

### Elsewhere in the ecosystem

- [WebAssembly runtimes in 2026](https://00f.net/2026/06/23/webassembly-runtimes-2026/) — Frank Denis benchmarks nine WebAssembly runtimes, including Bun's and Node/V8's. (not read: fetch limit)
- [Restrict issue creation to collaborators only](https://github.blog/changelog/2026-06-29-restrict-issue-creation-to-collaborators-only/) — GitHub lets repos limit issue creation to collaborators with write access. (not read: fetch limit)
- [Flow's OCaml to Rust port](https://medium.com/flow-type/flows-ocaml-to-rust-port-78b95bcf49e9) — Meta ported the Flow type checker from OCaml to Rust. (not read: fetch limit)
- [pnpr](https://pnpm.io/pnpr/) — Experimental pnpm-compatible npm registry server written in Rust. (not read: fetch limit)
- [Highlights from Git 2.55](https://github.blog/open-source/git/highlights-from-git-2-55/) — Adds `git history fixup` for amending earlier commits and faster `git status` on Linux. (not read: fetch limit)
- [PostgreSQL 19 Beta 1 released](https://www.postgresql.org/about/news/postgresql-19-beta-1-released-3313/) — Postgres 19 beta, final release expected in September. (not read: fetch limit)
- [What's interesting in PostgreSQL 19](https://www.snowflake.com/en/blog/engineering/postgresql-19-features-beta/) — Craig Kerstiens previews the Postgres 19 features that matter for users and developers. (not read: fetch limit)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 2.9 adds `deno desktop`, lockfile import and faster startup. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript compiler; 7.0 RC is the Go-native port. · area: build-tooling
- [npm](https://github.com/npm/cli) — npm CLI; v12 previews disable install scripts by default and tighten `.npmrc` parsing. · area: build-tooling
- [Node.js](https://nodejs.org/) — v26.4 adds experimental package maps and `node:vfs`. · area: runtime
- [ai](https://www.npmjs.com/package/ai) — Vercel AI SDK, v7 released. · area: ai-llm
- [formisch](https://www.npmjs.com/package/@formisch/core) — Schema-first headless type-safe form state; v1 RC. · area: frontend-ui
- [prettier](https://www.npmjs.com/package/prettier) — Code formatter; 3.9 released. · area: build-tooling
- [Rspack](https://github.com/web-infra-dev/rspack) — Rust webpack-compatible bundler; 2.1 released. · area: build-tooling
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; v43 released. · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 10.6 released. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 11.9 released, plus the experimental pnpr registry. · area: build-tooling
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM that was blocked from publishing by the packument size limit. · area: databases-orms
- [Nub](https://github.com/nubjs/nub) — Rust CLI that augments Node.js with TS support, faster runners, a package manager and version management. · area: runtime
- [Gea](https://github.com/dashersw/gea) — Compiler-first reactive UI framework with no VDOM. · area: frontend-ui
- [qr-code](https://github.com/educastellano/qr-code) — QR-code web component, 2.0 is ESM only. · area: frontend-ui
- [spartan/ui](https://spartan.ng/) — shadcn/ui-style primitives for Angular, 1.0. · area: frontend-ui
- [Wakaru](https://github.com/pionxzh/wakaru) — JavaScript decompiler and bundle splitter, 1.6. · area: build-tooling
- [TurboRes](https://github.com/Vanilagy/turbores) — Zig/WASM ProRes decoder for JS, 1.0. · area: utilities
- [ngx-charts](https://github.com/swimlane/ngx-charts) — Angular charting framework, 24.0. · area: frontend-ui
- [GopherJS](https://github.com/gopherjs/gopherjs) — Go-to-JavaScript transpiler, 1.21.0. · area: build-tooling
- [whatwg-url](https://www.npmjs.com/package/whatwg-url) — WHATWG URL Standard implementation, 17.0. · area: utilities
- [StyleX](https://github.com/facebook/stylex) — Compile-time CSS-in-JS used in Linear's migration. · area: frontend-ui
- [Chrono](https://www.npmjs.com/package/chrono-node) — Natural-language date parser. · area: utilities
- [TanStack Query](https://www.npmjs.com/package/@tanstack/vue-query) — Async state and data-fetching library (Vue adapter). · area: frontend-ui
- [Flow](https://github.com/facebook/flow) — Meta's static type checker, now ported from OCaml to Rust. · area: build-tooling
- [Git](https://git-scm.com/) — 2.55 adds `git history fixup`. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org/) — Postgres 19 in beta. · area: databases-orms

## Worth learning next

- Node's permission model (`--permission`) and how to restrict fs and network access for a service, as the second half of npm supply-chain defence.
- Package maps vs `node_modules` resolution in Node 26, and what it means for monorepo start-up times.
- Trying TypeScript 7 RC on a large backend codebase to measure type-check time.

## Source

- Issue on the web: https://javascriptweekly.com/issues/792
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f196b99450232f)
