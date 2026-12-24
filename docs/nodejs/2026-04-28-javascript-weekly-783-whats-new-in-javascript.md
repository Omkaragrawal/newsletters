---
title: "What's actually new in JavaScript (and what's coming next)"
source: "JavaScript Weekly"
date: 2026-04-28
topic: nodejs
tags: [javascript, ecmascript, pnpm, typescript, supply-chain-security, bundlers]
link: "https://javascriptweekly.com/issues/783"
gmail_thread: "19dd51cb2118626a"
---

## Summary

JavaScript Weekly #783 leads with pnpm 11, which turns on supply-chain protections by default and moves its store index to SQLite, and with the TypeScript 7.0 beta, the Go port with roughly 10x faster compiles. It also flags Node.js 26 (Temporal on by default via V8 14.6), GitHub's reliability update, Rspack 2.0, and a round-up article of every useful ES2025/ES2026 feature. Tools include TSRX (a JSX alternative), Nano Stores, hyperid 4 and Fresh 2.3.

## Key takeaways

- pnpm 11 defaults `minimumReleaseAge` to one day, so freshly published (possibly malicious) versions are not installed until they are 24 hours old; it also needs Node 22+, is ESM-only, and moves non-auth settings out of `.npmrc` into `pnpm-workspace.yaml`.
- `onlyBuiltDependencies` becomes `allowBuilds` in pnpm 11 and install scripts are strict by default, so check CI after upgrading.
- ES2025/2026 give backend code useful built-ins: iterator helpers (lazy map/filter/take), Set algebra, `Promise.try`, `Map.getOrInsertComputed`, `Math.sumPrecise`, `Uint8Array` base64/hex and `JSON.parse` source text for exact big integers.
- Temporal is Stage 4 (ES2027) and on by default in Node 26; `using` for resource cleanup and `AsyncContext` (like AsyncLocalStorage) are still in progress.
- TypeScript 7 is "close to production-ready", but its stable programmatic API only arrives in 7.1, so tools built on the compiler API should wait.
- GitHub's outages are blamed on growth from agentic workflows; it is isolating Git and Actions from other workloads and moving hot paths from Ruby to Go.

## Links

- [pnpm 11.0 released](https://pnpm.io/blog/releases/11.0) — Supply-chain settings on by default (one-day minimum release age, blocked exotic subdependencies, strict dependency builds), an SQLite store index, native publish/login commands, a `pack-app` command that builds Node SEA executables, and breaking changes (Node 22+, pure ESM, `.npmrc` limited to registry/auth, `allowBuilds`).
- [pnpm motivation](https://pnpm.io/motivation) — pnpm's case for its content-addressable store and strict node_modules layout. (not read: fetch limit)
- [pnpm pack-app](https://pnpm.io/11.x/cli/pack-app) — Docs for packaging an app into a standalone executable. (not read: fetch limit)
- [Migrating to pnpm 11](https://pnpm.io/11.x/migration) — Upgrade guide for v10 users. (not read: fetch limit)
- [Pacquet](https://github.com/pnpm/pacquet) — The Rust port of pnpm, where work has resumed. (not read: fetch limit)
- [Aube](https://aube.en.dev/) — A new performance-focused package manager from the creator of mise, with [benchmarks](https://aube.en.dev/benchmarks.html). (not read: fetch limit)
- [Announcing TypeScript 7.0 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-beta/) — The Go-based compiler with about 10x faster builds; TS 6.0's deprecations smooth the v5-to-v7 path, some JavaScript-file behaviour changes, and a stable API waits for 7.1. (not read: fetch limit)
- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — The bridge release whose deprecations and config changes prepare for v7. (not read: fetch limit)
- [Node.js 26.0 release notes preview](https://github.com/nodejs/node/pull/62526) — The release PR for Node 26 (Current), which upgrades to V8 14.6 and enables Temporal by default. (not read: fetch limit)
- [An update on GitHub availability](https://github.blog/news-insights/company-news/an-update-on-github-availability/) — GitHub attributes recent outages to fast growth from agentic workflows (it now plans for 30x scale) and compounding bottlenecks; a 23 April merge-queue bug produced wrong squash-merge commits in 658 repos, and the fix plan is availability first, workload isolation, removing single points of failure and moving hot code from Ruby to Go.
- [NodeConf EU](https://www.nodeconf.eu/) — Node conference in Bologna, 29-30 September, with an open CFP. (not read: fetch limit)
- [Announcing Rspack 2.0](https://rspack.rs/blog/announcing-2-0) — The Rust webpack-compatible bundler is about 10% faster than 1.7, with better tree shaking and experimental React Server Components support; [Rsbuild 2.0](https://rsbuild.rs/blog/v2-0) shipped too. (not read: fetch limit)
- [Announcing Lingui 6.0](https://lingui.dev/blog/2026/04/22/announcing-lingui-6.0) — Major release of the framework-agnostic i18n library. (not read: fetch limit)
- [What's actually new in JavaScript (and what's coming next)](https://neciudan.dev/whats-new-in-javascript) — One-page tour of ES2025 (iterator helpers, Set methods, JSON modules, Promise.try, RegExp.escape, Float16Array, Intl.DurationFormat), ES2026 (Math.sumPrecise, Uint8Array base64/hex, Error.isError, Iterator.concat, Map.getOrInsert, Array.fromAsync, JSON.parse source text) and what is still coming (Temporal at Stage 4, `using`, `import defer`, AsyncContext, decorators, pattern matching; Records and Tuples withdrawn).
- [Debugging WASM in Chrome DevTools](https://eli.thegreenplace.net/2026/debugging-wasm-in-chrome-devtools/) — Tips for using DevTools' WebAssembly debugger. (not read: fetch limit)
- [Writing Node.js addons with .NET Native AOT](https://devblogs.microsoft.com/dotnet/writing-nodejs-addons-with-dotnet-native-aot/) — How to build native Node addons in C# and other .NET languages. (not read: fetch limit)
- [The simplest C-to-WebAssembly-to-JS pipeline](https://github.com/peterc/webassembly-simplest-demo) — Minimal demo repo compiling a C function to WASM and calling it from JS. (not read: fetch limit)
- [Upgrade Cypress to TypeScript 6.0](https://glebbahmutov.com/blog/upgrade-cypress-to-typescript-v6/) — Notes on moving a Cypress test suite to TS 6. (not read: fetch limit)
- [Is Your Site Agent-Ready?](https://isitagentready.com/) — Cloudflare tool that scores how well a site works for AI agents. (not read: fetch limit)
- [Cloudflare agent skills](https://github.com/cloudflare/skills) — Skills that help coding agents build on Cloudflare's platform. (not read: fetch limit)
- [How good engineers write bad code at big companies](https://www.seangoedecke.com/bad-code-at-big-companies/) — Sean Goedecke on why strong engineers ship poor code inside large organisations. (not read: fetch limit)
- [Men who stare at walls](https://www.alexselimov.com/posts/men_who_stare_at_walls/) — A short case for ten minutes of doing nothing to get unstuck. (not read: fetch limit)

## Packages and tools

- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; v11 adds one-day minimum release age by default, SQLite store index, native publishing and pack-app · area: build-tooling
- [aube](https://aube.en.dev/) — New performance-focused JS package manager from the mise author · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — 7.0 beta is the Go port with about 10x faster compilation · area: build-tooling
- [@rspack/core](https://www.npmjs.com/package/@rspack/core) — Rust webpack-compatible bundler; 2.0 is faster with better tree shaking and experimental RSC · area: build-tooling
- [@rsbuild/core](https://www.npmjs.com/package/@rsbuild/core) — Rspack-based build tool; 2.0 released · area: build-tooling
- [@nuxt/ui](https://www.npmjs.com/package/@nuxt/ui) — Vue UI library; 4.7 adds Listbox and a Prompt component · area: frontend-ui
- [@lingui/core](https://www.npmjs.com/package/@lingui/core) — i18n/l10n library; 6.0 released · area: utilities
- [@huggingface/transformers](https://www.npmjs.com/package/@huggingface/transformers) — Transformers.js, run ML models in JS; 4.2.0 · area: ai-llm
- [electron](https://www.npmjs.com/package/electron) — Desktop apps with web tech; 41.3.0 · area: frontend-ui
- [etherpad](https://github.com/ether/etherpad) — Collaborative real-time editor; v2.7.0 · area: frontend-ui
- [TSRX](https://tsrx.dev/) — TypeScript language extension for declarative UIs with control flow and scoped styles; compiles to React, Preact, Solid and Ripple · area: frontend-ui
- [lightweight-charts](https://www.npmjs.com/package/lightweight-charts) — TradingView's canvas charting library for financial data; 5.2 · area: frontend-ui
- [nanostores](https://www.npmjs.com/package/nanostores) — 286-byte atomic state manager for any framework; 1.3 · area: frontend-ui
- [bwip-js](https://www.npmjs.com/package/bwip-js) — Barcode generator supporting 100+ symbologies; 4.10 · area: utilities
- [Fresh](https://deno.com/blog/fresh-2.3) — Deno full-stack framework; 2.3 adds WebSockets, zero JS by default and View Transitions · area: web-frameworks
- [mediabunny](https://www.npmjs.com/package/mediabunny) — JS toolkit for reading and writing media files; 1.41.0 · area: utilities
- [hyperid](https://www.npmjs.com/package/hyperid) — Fast unique ID generator for Node and browsers; 4.0 · area: utilities
- [svelte-bricks](https://www.npmjs.com/package/svelte-bricks) — Svelte masonry layout with SSR; 0.5 · area: frontend-ui
- [focus-trap](https://www.npmjs.com/package/focus-trap) — Traps keyboard focus inside a DOM node; 8.1 · area: frontend-ui
- [CheerpJ](https://labs.leaningtech.com/blog/cheerpj-4.3) — Runs unmodified Java apps in the browser; 4.3 · area: runtime
- [qrcode.vue](https://www.npmjs.com/package/qrcode.vue) — Vue QR code component; 3.9 · area: frontend-ui
- [Chip Player JS](https://chiptune.app/) — Browser player for 300,000+ chiptune and game music files · area: utilities
- [Datatype](https://franktisellano.github.io/datatype/) — Variable font that renders text expressions as inline charts · area: frontend-ui

## Worth learning next

- Turn on (or keep) pnpm's minimum release age and strict builds in your Node services, and add the same idea to npm/Renovate policies.
- Try iterator helpers and `Map.getOrInsertComputed` in a Node 24/26 service for streaming and caching code; plan a Temporal migration for date handling.
- Test the TypeScript 7 beta (`tsgo`) on a large backend repo to measure build-time gains.

## Source

- Issue on the web: https://javascriptweekly.com/issues/783
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd51cb2118626a)
