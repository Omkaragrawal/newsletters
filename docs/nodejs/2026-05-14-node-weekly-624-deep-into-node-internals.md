---
title: "Node Weekly #624: Let's go deep into Node's internals"
source: "Node Weekly"
date: 2026-05-14
topic: nodejs
tags: [node-weekly, nodejs-internals, observability, bun, http3, monorepo-tooling]
link: "https://nodeweekly.com/issues/624"
gmail_thread: "19e26ed91fd5b86f"
---

## Summary

The lead item is NodeBook, a free in-depth guide to Node.js internals whose first volume is now finished. Around it are a hands-on tour of Node 26, Sentry's push to replace APM monkey-patching with `diagnostics_channel`/TracingChannel instrumentation, a look at why tail calls never shipped in V8, and an intro to HTTP/3 with the experimental `node:quic` module. Tools include Bun 1.3.14 with a built-in image API and HTTP/3, Syncpack 15, Counterfact, pnpm 11.1 and a web-features CLI.

## Key takeaways

- NodeBook Volume I (eight advanced chapters on Node internals) is complete; Volume II will cover network I/O and APIs.
- Node 26 becomes LTS in October, so the "what's new" tour is worth reading before planning upgrades.
- Sentry is moving JavaScript APM away from monkey-patching toward `diagnostics_channel`-based hooks that libraries publish themselves, and tracks which packages have adopted them.
- V8 never shipped ES2015 proper tail calls, so deep recursion still overflows the stack; a trampoline is the practical workaround.
- Jest 30.4 improves ESM, Temporal and React 19 support and can use `require(esm)` on Node 24.9+ behind a flag.
- Syncpack 15 adds pnpm and Bun catalog support and a default one-day minimum release age, another sign that install cooldowns are becoming standard supply-chain hygiene.
- vm2 users should note the sandbox escape and Socket's free certified patches.

## Links

### Featured

- [NodeBook: An Advanced Guide to Node.js Internals](https://www.thenodebook.com/) — Ishtmeet Singh's guide to how Node works under the hood; the first volume of eight chapters is done and a second on network I/O and APIs is in progress. (summary from the issue)
- [What's New in Node.js 26](https://nodejsdesignpatterns.com/blog/whats-new-in-nodejs-26/) — Luciano Mammino walks through practical Node 26 features that are easy to miss, ahead of the line going LTS in October. (summary from the issue)
- [Fixing JavaScript Observability, One Library at a Time](https://blog.sentry.io/fixing-javascript-observability/) — Sentry explains its effort to replace monkey-patching in APM tools with `diagnostics_channel`-based instrumentation built into libraries, and tracks how many packages have merged support. (summary from the issue)
- [Your Recursion is Lying to You](https://blog.gaborkoos.com/posts/2026-05-09-Your-Recursion-Is-Lying-to-You/) — Gabor Koos explains why tail call optimization from ES2015 never landed in V8 and shows a trampoline pattern that avoids stack overflows. (summary from the issue)
- [Using HTTP/3 Over QUIC in Node.js](https://www.jasnell.me/posts/quic-part-4) — James Snell introduces building HTTP/3 clients and servers on the experimental `node:quic` module. (summary from the issue)

### In brief

- [Node v22.22.3 (LTS)](https://nodejs.org/en/blog/release/v22.22.3) — LTS release with many dependency updates, npm 10.9.8 and several backported V8 fixes. (summary from the issue)
- [Jest 30.4.0](https://github.com/jestjs/jest/releases/tag/v30.4.0) — Release improving ESM, Temporal and React 19 support, with `require(esm)` available behind a flag on Node 24.9+. (summary from the issue)
- [Free certified patches for the critical vm2 sandbox escape](https://socket.dev/blog/free-certified-patches-for-critical-vm2-sandbox-escape) — Socket offers certified patches for vm2, the Node sandboxing library hit by a sandbox escape flaw. (summary from the issue)
- [Node.js 26.x now available on Vercel Sandbox](https://vercel.com/changelog/node-js-26-x-now-available-on-vercel-sandboxes) — Vercel's changelog note that its Sandbox product now runs Node 26. (summary from the issue)

### Code and tools

- [Bun v1.3.14](https://bun.com/blog/bun-v1.3.14) — Bun release adding a built-in `Bun.Image` API, a global virtual store for the package manager, experimental HTTP/3 in `Bun.serve`, HTTP/2 and HTTP/3 in `fetch`, and more Node compatibility. (summary from the issue)
- [Syncpack 15.0](https://syncpack.dev/) — CLI that finds and fixes mismatched dependency versions across a monorepo; v15 adds pnpm and Bun catalogs and a one-day release-age cooldown by default. (summary from the issue)
- [Counterfact: An OpenAPI-Driven API Simulator](https://counterfact.dev/) — Turns an OpenAPI spec into a live, stateful Node mock server with typed handlers, hot reload and a REPL. (summary from the issue)
- [pnpm 11.1](https://pnpm.io/blog/releases/11.1) — Adds `pnpm bugs`, `pnpm audit signatures` for ECDSA signature checks, and a `gh:` prefix for installing from GitHub Packages. (summary from the issue)
- [wf: web-features-cli](https://www.npmjs.com/package/web-features-cli) — Patrick Brosset's CLI for looking up web platform feature support, known bugs and docs from the terminal. (summary from the issue)

### Elsewhere in the ecosystem

- [zero-native](https://zero-native.dev/) — An early Vercel framework for native JavaScript desktop apps with a Zig core and a choice of system WebView or Chromium. (summary from the issue)
- [Wakaru](https://github.com/pionxzh/wakaru) — Rust tool that unpacks minified JavaScript bundles back into readable modules. (summary from the issue)
- [Electron to Tauri migration of Fluxzy Desktop](https://fluxzy.io/resources/blogs/electron-to-tauri-migration-fluxzy-desktop) — The developer of an HTTPS debugging tool describes moving it from Electron to Rust-based Tauri. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 22.22.3 LTS brings dependency updates, npm 10.9.8 and V8 backports, and Node 26 goes LTS in October. · area: runtime
- [jest](https://github.com/jestjs/jest) — Test runner; 30.4 improves ESM, Temporal and React 19 support. · area: testing
- [vm2](https://www.npmjs.com/package/vm2) — Sandboxing library for running untrusted code; hit by a sandbox escape, with certified patches from Socket. · area: security
- [Socket](https://socket.dev/) — Supply-chain security service that published patches for vm2. · area: security
- [Vercel Sandbox](https://vercel.com/changelog/node-js-26-x-now-available-on-vercel-sandboxes) — Isolated compute product from Vercel, now supporting Node 26. · area: devops-infra
- [Bun](https://bun.com/blog/bun-v1.3.14) — JavaScript runtime and toolkit; 1.3.14 adds `Bun.Image`, HTTP/3 in `Bun.serve` and HTTP/2/3 in `fetch`. · area: runtime
- [syncpack](https://syncpack.dev/) — Monorepo dependency version linter; 15.0 adds catalog support and a default release-age cooldown. · area: build-tooling
- [Counterfact](https://github.com/counterfact/api-simulator) — OpenAPI-driven, stateful API simulator for Node. · area: testing
- [pnpm](https://pnpm.io/blog/releases/11.1) — Package manager; 11.1 adds `pnpm bugs`, `pnpm audit signatures` and `gh:` installs. · area: build-tooling
- [web-features-cli](https://www.npmjs.com/package/web-features-cli) — CLI (`wf`) for checking web platform feature support. · area: cli-terminal
- [zero-native](https://zero-native.dev/) — Framework for native JavaScript desktop apps with a Zig core. · area: frontend-ui
- [Wakaru](https://github.com/pionxzh/wakaru) — Rust-based decompiler for minified JS bundles. · area: build-tooling

## Worth learning next

- `diagnostics_channel` and TracingChannel, and how they could replace monkey-patched instrumentation in your own services.
- HTTP/3 and QUIC basics, and when `node:quic` would be worth trying behind a load balancer.
- Release-age cooldowns in pnpm/Syncpack for monorepo supply-chain safety.

## Source

- Issue on the web: https://nodeweekly.com/issues/624
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e26ed91fd5b86f)
