---
title: "Cryptographically valid malware hits npm"
source: "JavaScript Weekly"
date: 2026-05-12
topic: nodejs
tags: [supply-chain-security, npm, github-actions, bundlers, javascript-weekly]
link: "https://javascriptweekly.com/issues/785"
gmail_thread: "19e1d7b69a1f3eda"
---

## Summary

JavaScript Weekly #785 leads with the TanStack npm compromise: a new Shai-Hulud worm strain published malicious TanStack versions (and hit about 170 other packages) without stealing maintainer credentials, by chaining `pull_request_target` abuse, CI cache poisoning and OIDC token theft from runner memory. Other headlines are Rolldown 1.0 (the Rust bundler behind Vite 8), notes from the Node.js collaboration summit, Node 26.1 adding experimental official FFI, Bun's Rust port passing 99.8% of its tests, and Electron 42 dropping its postinstall binary download. Articles and tools cover 33 JS Concepts, libraries that shaped web APIs, a React-to-Web-Components migration, Valibot, Vercel's Zig-based zero-native desktop framework and the Wakaru unbundler.

## Key takeaways

- Trusted publishing isn't enough on its own: the TanStack attack produced validly signed, provenance-bearing packages by abusing CI (`pull_request_target`, cache poisoning, OIDC tokens read from runner memory), so the CI workflow is now the thing to harden.
- The malicious versions were live for only 26 minutes, so an install-time cooldown (`npm config set min-release-age=7`, pnpm `minimumReleaseAge`) would have blocked them entirely.
- The payload included a tripwire that deletes files when it detects token revocation, so incident response should isolate machines before revoking tokens.
- Audit GitHub Actions workflows with zizmor for risky triggers and injection paths.
- Rolldown 1.0 keeps the Rollup plugin API while being 10–30x faster than Rollup.
- Node 26.1 adds experimental official FFI; Electron 42 stops downloading its binary in a postinstall script for security.

## Links

### Top stories

- [Anatomy of the TanStack npm compromise](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — TanStack's postmortem of malicious versions pushed via a CI attack chain rather than stolen credentials. (not read: fetch limit)
- [Mini Shai-Hulud is back](https://www.stepsecurity.io/blog/mini-shai-hulud-is-back-a-self-spreading-supply-chain-attack-hits-the-npm-ecosystem) — StepSecurity's analysis of the self-spreading worm strain behind the attack. (not read: fetch limit)
- [Mass npm supply chain attack: TanStack, Mistral and more](https://safedep.io/mass-npm-supply-chain-attack-tanstack-mistral/) — SafeDep's tally of the roughly 170 other affected packages. (not read: fetch limit)
- [Announcing Rolldown 1.0](https://voidzero.dev/posts/announcing-rolldown-1-0) — VoidZero's stable release of the Rust bundler powering Vite 8, Rollup-plugin compatible and much faster. (not read: fetch limit)

### In brief

- [Node.js Collaboration Summit 2026, London](https://nodejs.org/en/blog/events/collab-summit-2026-london) — Notes on what the Node.js team is working on now. (not read: fetch limit)
- [Jarred Sumner on Bun's Rust port](https://x.com/jarredsumner/status/2053047748191232310) — The ~960k-line Zig-to-Rust rewrite passes 99.8% of Bun's existing tests. (not read: failed)
- [Mazes of Menace: port NetHack to JavaScript](https://mazesofmenace.ai/) — A challenge and leaderboard testing whether LLMs can port NetHack perfectly; a transpiled version is closest so far. (not read: fetch limit)
- [Querying through the Shadow DOM with Firefox's $$$](https://remysharp.com/2026/05/01/devtools-how-to-query-through-the-shadow-dom) — Remy Sharp on a Firefox DevTools helper that queries inside shadow roots. (not read: fetch limit)

### Releases

- [Jest 30.4.0](https://github.com/jestjs/jest/releases/tag/v30.4.0) — Better ESM, Temporal and React 19 support. (not read: fetch limit)
- [Node.js 26.1.0](https://nodejs.org/en/blog/release/v26.1.0) — Adds experimental official FFI support. (not read: fetch limit)
- [Node.js 26.0.0](https://nodejs.org/en/blog/release/v26.0.0) — The previous week's major release that brought the Temporal API. (not read: fetch limit)
- [Node Weekly #623](https://nodeweekly.com/issues/623) — Writeup of what official FFI in Node means. (not read: fetch limit)
- [Electron 42](https://www.electronjs.org/blog/electron-42-0) — Chromium 148, Node 24.15, V8 14.8, and no more postinstall binary download. (not read: fetch limit)
- [Capacitor 9 starts here](https://ionic.io/blog/capacitor-9-starts-here) — First alpha of Capacitor 9. (not read: fetch limit)
- [Playwright 1.60.0](https://github.com/microsoft/playwright/releases/tag/v1.60.0) — New Playwright release. (not read: fetch limit)
- [Mantine 9.2](https://github.com/mantinedev/mantine/releases/tag/9.2.0) — React component library release. (not read: fetch limit)

### Articles and videos

- [33 JavaScript Concepts](https://33jsconcepts.com/) — The long-running repo turned into a full site covering core JS concepts and more. (not read: fetch limit)
- [33 fundamentals every JavaScript developer should know](https://medium.com/@steveandc/33-fundamentals-every-javascript-developer-should-know-13dd720a90d1) — The original Medium article behind the project. (not read: fetch limit)
- [33-js-concepts repo](https://github.com/leonardomso/33-js-concepts) — The popular GitHub repo version. (not read: fetch limit)
- [Beyond the 33](https://33jsconcepts.com/beyond/getting-started/overview) — Extra concepts past the original list. (not read: fetch limit)
- [9 times the web platform was influenced by JavaScript libraries](https://jadjoubran.io/blog/web-platform-influenced-by-libraries) — How Lodash, Dojo, jQuery and others did "R&D in production" for later browser APIs. (not read: fetch limit)
- [From React to Web Components: a migration that saved 100 KB](https://evilmartians.com/chronicles/from-react-to-native-web-with-nanotags-a-migration-that-saved-100kb) — Evil Martians on moving a site to native Web Components and the nanotags library that came out of it. (not read: fetch limit)
- [Why migrate to Valibot?](https://valibot.dev/blog/why-migrate-to-valibot/) — The case for Valibot's modular, small-bundle schema validation over Zod. (not read: fetch limit)
- [Valibot v1.4 release notes](https://valibot.dev/blog/valibot-v1.4-release-notes/) — What's new in 1.4. (not read: fetch limit)
- [A vanilla routing experiment](https://danielabaron.me/blog/a-vanilla-routing-experiment/) — Pitfalls of building client-side routing without a framework. (not read: fetch limit)
- [Preserving DOM changes across live reloads](https://kittygiraudel.com/2026/05/01/preserving-dom-changes-across-live-reloads/) — Keeping DOM state when a dev server reloads. (not read: fetch limit)
- [I keep tripping over true, false, true](https://allthingssmitty.com/2026/05/11/i-keep-tripping-over-true-false-true/) — On confusing positional boolean arguments. (not read: fetch limit)
- [Stop using Yarn Classic](https://charpeni.com/blog/stop-using-yarn-classic) — Why to move off Yarn 1. (not read: fetch limit)
- [Introducing TanStack Form](https://frontendmasters.com/blog/introducing-tanstack-form/) — An introduction to TanStack's form library. (not read: fetch limit)

### Code and tools

- [zero-native](https://zero-native.dev/) — Vercel Labs' framework for desktop apps on a Zig core with the system WebView or Chromium. (not read: fetch limit)
- [zero-native examples](https://github.com/vercel-labs/zero-native/tree/main/examples) — Vanilla, React, Svelte and Vue examples. (not read: fetch limit)
- [Wakaru online playground](https://wakaru.vercel.app/) — Try the unbundler in the browser. (not read: fetch limit)
- [pnpm 11.1](https://github.com/pnpm/pnpm/releases/tag/v11.1.0) — `gh:` prefix for GitHub Packages, `pnpm bugs`, and `pnpm audit signatures` checking ECDSA registry signatures. (not read: fetch limit)
- [Astro 6.3](https://astro.build/blog/astro-630/) — Experimental advanced routing with support for frameworks such as Hono. (not read: fetch limit)
- [Syncpack 15.0](https://github.com/JamieMason/syncpack/releases/tag/15.0.0) — Full support for pnpm and Bun catalogs. (not read: fetch limit)
- [Expo SDK 56 beta](https://expo.dev/changelog/sdk-56-beta) — Faster React Native builds; Jetpack Compose and SwiftUI APIs go stable. (not read: fetch limit)

## Packages and tools

- [zizmor](https://docs.zizmor.sh/) — Static analyser for GitHub Actions workflow security issues. · area: security
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; `minimumReleaseAge` delays new versions, 11.1 adds signature auditing. · area: build-tooling
- [rolldown](https://www.npmjs.com/package/rolldown) — Rust-based bundler reaching 1.0, Rollup-plugin compatible. · area: build-tooling
- [jest](https://www.npmjs.com/package/jest) — Testing framework, 30.4.0 improves ESM, Temporal, React 19. · area: testing
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework, v42 removes postinstall download. · area: frontend-ui
- [@capacitor/core](https://www.npmjs.com/package/@capacitor/core) — Native runtime for web apps, 9.0 alpha. · area: frontend-ui
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation and testing, 1.60.0. · area: testing
- [@mantine/core](https://www.npmjs.com/package/@mantine/core) — React component library, 9.2. · area: frontend-ui
- [nanotags](https://nanotags.psdcoder.dev/) — Small library for building native Web Components. · area: frontend-ui
- [valibot](https://www.npmjs.com/package/valibot) — Modular TypeScript schema validation, v1.4.0. · area: data-validation
- [zero-native](https://github.com/vercel-labs/zero-native) — Zig + WebView desktop app framework from Vercel Labs. · area: frontend-ui
- [Neutralinojs](https://neutralino.js.org/) — Lightweight desktop app framework. · area: frontend-ui
- [wakaru](https://github.com/pionxzh/wakaru) — Turns minified bundles back into readable modules. · area: build-tooling
- [BlueJS](https://bluejs.dev) — Closed-source AOT compiler from JavaScript to small binaries, optional QuickJS. · area: runtime
- [PerryTS](https://www.perryts.com/) — Open-source option for compiling TypeScript to native binaries. · area: runtime
- [astro](https://www.npmjs.com/package/astro) — Web framework, 6.3 adds advanced routing. · area: web-frameworks
- [hono](https://www.npmjs.com/package/hono) — Multi-runtime web framework usable inside Astro's routing. · area: web-frameworks
- [syncpack](https://www.npmjs.com/package/syncpack) — Monorepo dependency version manager, 15.0. · area: build-tooling
- [expo](https://www.npmjs.com/package/expo) — React Native framework, SDK 56 beta. · area: frontend-ui
- [@mdxeditor/editor](https://www.npmjs.com/package/@mdxeditor/editor) — Markdown editor React component, 4.0. · area: frontend-ui
- [@tanstack/react-form](https://www.npmjs.com/package/@tanstack/react-form) — Type-safe form state library. · area: frontend-ui
- [Bun](https://github.com/oven-sh/bun) — JS runtime being ported from Zig to Rust. · area: runtime

## Worth learning next

- Hardening GitHub Actions: avoid `pull_request_target` with checkout of PR code, scope OIDC permissions, and don't share caches across trust levels.
- Set a release-age cooldown in your Node projects' npm/pnpm config and add zizmor to CI.
- Node 26's experimental FFI and when it replaces native addons.

## Source

- Issue on the web: https://javascriptweekly.com/issues/785
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1d7b69a1f3eda)
