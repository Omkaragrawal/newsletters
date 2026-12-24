---
title: "Electrobun v1: Bun-powered desktop apps in 12MB bundles"
source: "JavaScript Weekly"
date: 2026-02-18
topic: nodejs
tags: [javascript-weekly, typescript, bun, desktop-apps, fetch, digest]
link: "https://javascriptweekly.com/issues/773"
gmail_thread: "19c6d2f45ebc30dd"
---

## Summary

JavaScript Weekly #773 (February 17, 2026) leads with TanStack Hotkeys, a new alpha keyboard-shortcut library, and the TypeScript 6.0 beta, a cleanup release ahead of the Go-based TypeScript 7. Releases include Biome 2.4, React Native 0.84 with Hermes V1 as default, and Node.js 25.6.1 and 24.13.1. Articles cover a production guide to HTTP requests in Node.js with fetch, billion-row virtual scrolling, and a case against JS-heavy front ends. Tools include Electrobun v1 for Bun-based desktop apps in ~12 MB bundles, a fetch network simulator, and Rari, a Rust-backed React Server Components framework. Elsewhere: WebMCP, Cloudflare's Markdown-for-agents, and an agent-swarm attempt at rebuilding SQLite.

## Key takeaways

- TypeScript 6.0 is a "fix your tsconfig" release: `--strict` is now on by default and `types` defaults to `[]`, among many breaking changes and deprecations meant to ease the move to the native TypeScript 7 later in the year.
- Production `fetch` in Node.js needs explicit timeouts (AbortSignal), retries with backoff, concurrency limits, streaming for large bodies and a mocking strategy; the Node.js Design Patterns guide walks through all of these.
- Electrobun uses the OS web view (like Neutralino) with Bun as runtime and bundler, so desktop bundles can be ~12 MB versus Electron's bundled Chromium.
- Test resilience by intercepting `fetch` to drop, delay or throttle requests (fetch-network-simulator) rather than waiting for real bad networks.
- WebMCP (Chrome preview) and Cloudflare serving Markdown to agents both point to sites exposing agent-friendly interfaces directly.

## Links

### Featured

- [TanStack Hotkeys](https://tanstack.com/hotkeys/latest) — Type-safe, cross-platform hotkey toolkit in alpha, with multi-step sequences and shortcut recording; React first, other adapters wanted. ([overview](https://tanstack.com/hotkeys/latest/docs/overview)) (not read: fetch limit)
- [Announcing TypeScript 6.0 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0-beta/) — The bridge release to TypeScript 7, with new defaults and a long list of breaking changes and deprecations. (not read: fetch limit)
- [Progress on TypeScript 7 (December 2025)](https://devblogs.microsoft.com/typescript/progress-on-typescript-7-december-2025/) — Status of the Go-powered native compiler. (not read: fetch limit)

### In brief

- [State of React 2025 results](https://2025.stateofreact.com/en-US) — Survey results following State of JS. (not read: fetch limit)
- [WebMCP early preview](https://developer.chrome.com/blog/webmcp-epp) — Google's proposed standard for websites to expose capabilities to AI agents. (not read: fetch limit)

### Releases

- [Biome 2.4](https://biomejs.dev/blog/biome-v2-4/) — Formats and lints embedded CSS and GraphQL in JS, better Vue and Svelte support, HTML accessibility rules. (not read: fetch limit)
- [React Native 0.84](https://reactnative.dev/blog/2026/02/11/react-native-0.84) — Hermes V1 default on iOS and Android, precompiled iOS binaries, React 19.2.3. (not read: fetch limit)
- [Node.js 25.6.1 (Current)](https://nodejs.org/en/blog/release/v25.6.1) — Current-line patch release. (not read: fetch limit)
- [Node.js 24.13.1 (LTS)](https://nodejs.org/en/blog/release/v24.13.1) — LTS patch release. (not read: fetch limit)
- [sql.js 1.14.0](https://sql.js.org/) — SQLite compiled to JavaScript/WASM. (not read: fetch limit)

### Articles and videos

- [Experiments with CodeMirror](https://aziis98.com/blog/codemirror-review-tool/) — Building a VS Code-style change-review feature on CodeMirror's extension system. (not read: fetch limit)
- [How to make an HTTP request in Node.js](https://nodejsdesignpatterns.com/blog/nodejs-http-request/) — Luciano Mammino's guide to fetch in production: timeouts, streaming, retries, concurrency and mocking. (not read: fetch limit)
- [Implementing virtual scrolling at billion-row scale](https://rednegra.net/blog/20260212-virtual-scroll/) — The challenges behind the HighTable component that renders billions of rows. (not read: fetch limit)
- [JS-heavy approaches aren't compatible with long-term performance goals](https://sgom.es/posts/2026-02-13-js-heavy-approaches-are-not-compatible-with-long-term-performance-goals/) — An Automattic performance engineer argues for server-centric architectures. (not read: fetch limit)
- [Fun with TypeScript Generics](https://frontendmasters.com/blog/fun-with-typescript-generics/) — A deeper, niche use of generics. (not read: fetch limit)
- [Building Bulletproof React Components](https://shud.in/thoughts/build-bulletproof-react-components) — Practical tips from SWR's co-creator. (not read: fetch limit)
- [How Rolldown works: code splitting with bitset logic](https://www.atriiy.dev/blog/rolldown-high-performance-code-splitting) — How the Rust bundler computes chunks efficiently. (not read: fetch limit)
- [Angular Bindings: what are they and how do I use them?](https://spin.atomicobject.com/what-are-angular-bindings/) — Intro to Angular's binding types. (not read: fetch limit)

### Code and tools

- [Electrobun v1](https://blackboard.sh/blog/electrobun-v1/) — Launch post for the Bun-based cross-platform desktop runtime using the system web view; bundles from ~12 MB. ([docs](https://blackboard.sh/electrobun/docs/), [video](https://www.youtube.com/watch?v=Z4dNK1d6l6E)) (not read: fetch limit)

### Elsewhere

- [DPaint.js](https://dpaint.app/) — Web image editor modelled on Deluxe Paint; v0.2.0 adds animation, pen support and texture brushes ([history](https://dpaint.app/docs/#history)). (not read: fetch limit)
- [almostnode](https://almostnode.dev/) — Experimental Node.js runtime environment in the browser. (not read: fetch limit)
- [The CSS Selection 2026](https://www.projectwallace.com/the-css-selection/2026) — CSS usage report from 100,000+ sites; median 2,802 rules per site. (not read: fetch limit)
- [three-quake](https://mrdoob.github.io/three-quake/) and [three-descent](https://mrdoob.github.io/three-descent/) — The Three.js creator's browser ports of Quake and Descent. (not read: fetch limit)
- [Recreating SQLite with a swarm of agents](https://kiankyars.github.io/machine_learning/2026/02/12/sqlite.html) — An agent coordination experiment. (not read: fetch limit)
- [Markdown for agents](https://blog.cloudflare.com/markdown-for-agents/) — Cloudflare lets agents fetch Markdown versions of pages on Cloudflare-powered sites. (not read: fetch limit)

## Packages and tools

- [TanStack Hotkeys](https://tanstack.com/hotkeys/latest) — TanStack Hotkeys, alpha keyboard interaction toolkit. · area: frontend-ui
- [typescript](https://www.npmjs.com/package/typescript) — 6.0 beta with strict by default and many deprecations before TS 7. · area: build-tooling
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — 2.4 adds embedded CSS/GraphQL handling and HTML a11y rules. · area: build-tooling
- [react-native](https://www.npmjs.com/package/react-native) — 0.84 with Hermes V1 as default engine. · area: frontend-ui
- [Node.js](https://nodejs.org/) — 25.6.1 Current and 24.13.1 LTS releases. · area: runtime
- [sql.js](https://www.npmjs.com/package/sql.js) — SQLite in JavaScript/WASM, v1.14.0. · area: databases-orms
- [CodeMirror](https://codemirror.net/) — Extensible in-browser code editor component. · area: frontend-ui
- [hightable](https://github.com/hyparam/hightable) — React table component for billions of rows via virtual scrolling. · area: frontend-ui
- [Rolldown](https://github.com/rolldown/rolldown) — Rust bundler with bitset-based code splitting. · area: build-tooling
- [electrobun](https://github.com/blackboardsh/electrobun) — Bun-powered desktop app framework using the OS web view. · area: runtime
- [Neutralinojs](https://neutralino.js.org/) — Lightweight desktop app framework using the system web view. · area: runtime
- [Bun](https://bun.sh/) — JS runtime and bundler behind Electrobun. · area: runtime
- [fetch-network-simulator](https://github.com/thisiskps/fetch-network-simulator) — Intercepts fetch to drop, delay or throttle requests for resilience testing. · area: testing
- [Peek](https://github.com/adesignl/Peek) — Smart show/hide page header library that ignores small scrolls. · area: frontend-ui
- [Rari](https://rari.build/) — React Server Components framework with a Rust server runtime. · area: web-frameworks
- [broad-infinite-list](https://suhaotian.github.io/broad-infinite-list/) — Bidirectional infinite list for React and Vue. · area: frontend-ui
- [Perspective](https://github.com/perspective-dev/perspective) — 4.2, analytics and visualisation for large or streaming datasets. · area: frontend-ui
- [Dockview](https://dockview.dev/) — 5.0, zero-dependency layout manager with tabs, groups, grids and splits. · area: frontend-ui
- [stockfish.js](https://github.com/nmrugg/stockfish.js) — 18, WASM port of the Stockfish chess engine. · area: utilities
- [Ohm](https://github.com/ohmjs/ohm) — 17.5, parsing toolkit for parsers and interpreters. · area: utilities

## Worth learning next

- Audit a Node.js service's outbound fetch calls for timeouts, retries and concurrency limits using the Node.js Design Patterns guide.
- Try the TypeScript 6.0 beta on a backend repo to find tsconfig breakages before TypeScript 7.
- Chaos-test an API client with intercepted fetch failures.

## Source

- Issue on the web: https://javascriptweekly.com/issues/773
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6d2f45ebc30dd)
