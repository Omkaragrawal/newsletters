---
title: "JavaScript Weekly #787: npm and pnpm introduce staged publishing"
source: "JavaScript Weekly"
date: 2026-05-26
topic: nodejs
tags: [npm, supply-chain-security, deno, pnpm, build-tooling, javascript]
link: "https://javascriptweekly.com/issues/787"
gmail_thread: "19e657a43af56698"
---

## Summary

The lead story is npm's new staged publishing: a release sits in a review period and needs approval before it goes live, now supported by npm 11.15.0 and pnpm 11.3. Also in the issue: Deno 2.8 jumping to 76.4% Node.js compatibility, Microsoft's post-mortem of the Mini Shai-Hulud npm compromise, Yelp halving build times by moving from webpack to Rspack, Chrome's declarative partial updates, and an official Node.js codemod from Axios to fetch. It closes with a hard JavaScript crossword and tips on JS quirks.

## Key takeaways

- Staged publishing adds a human approval gate between `npm publish` and the package going live, which blunts the stolen-token attacks behind recent worms; GitHub also added `--allow-*` install-time options to limit where npm may fetch packages from.
- Deno 2.8 raised Node.js API compatibility from 42% to 76.4% (higher than Bun, per the issue) and no longer needs the `npm:` prefix when adding packages.
- Yelp cut build times in half by switching webpack to Rspack (a Rust drop-in), and found barrel files and re-exports were a big part of the cost.
- The Node.js team now ships an official codemod to move code from Axios to the built-in Fetch API.
- Node.js v26.2.0 (Current) and v24.16.0 (LTS) shipped; npm 12.0 has its first prerelease.
- JS quirks from the crossword tips: `0103 == 67` (legacy octal) and `0x43 == 67`; `123.`, `+123` and `+123.` all equal 123; assignments evaluate to the assigned value; tagged templates let you call `` console.log`hi` ``.

## Links

- [JS Crossword: all the answers are JavaScript](https://lyra.horse/fun/jscrossword/) — A hand-made crossword whose answers are JavaScript expressions that run in the browser, so window globals count (not read: fetch limit).

### Staged publishing

- [Staged publishing (npm Docs)](https://docs.npmjs.com/staged-publishing) — npm's docs for publishing into a staging state that must be approved before the version is visible on the registry (not read: fetch limit).
- [npm 11.15.0 release](https://github.com/npm/cli/releases/tag/v11.15.0) — npm CLI release that adds staged publishing support (not read: fetch limit).
- [pnpm 11.3](https://pnpm.io/blog/releases/11.3) — Adds `pnpm stage` for staged publishing, a `trustLockfile` setting for trust policies, and native `pkg`, `repo` and `set-script` commands (not read: fetch limit).
- [Staged publishing and new install-time controls for npm (GitHub Changelog)](https://github.blog/changelog/2026-05-22-staged-publishing-and-new-install-time-controls-for-npm/) — GitHub's broader announcement, including new `--allow-*` flags that restrict where npm may source packages from (not read: fetch limit).

### In brief

- [Web Serial support in Firefox](https://hacks.mozilla.org/2026/05/web-serial-support-in-firefox/) — Firefox 151 adds the Web Serial API, so page JavaScript can talk to microcontrollers, 3D printers and other serial devices (not read: fetch limit).
- [Saying goodbye to asm.js](https://spidermonkey.dev/blog/2026/05/20/saying-goodbye-to-asmjs.html) — SpiderMonkey now disables asm.js-specific optimisations by default (not read: fetch limit).
- [Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance) — Chrome's set of vetted skills that steer coding agents towards modern web practices, such as preloading pages on link hover (not read: fetch limit).
- [TC39 May 2026 agenda](https://github.com/tc39/agendas/blob/main/2026/05.md) — The agenda of last week's TC39 meeting; a roundup was still to come (not read: fetch limit).

### Releases

- [Storybook 10.4](https://storybook.js.org/blog/storybook-10-4/) — Adds first-class TanStack React support and lets agents set Storybook up in complex apps (not read: fetch limit).
- [Node.js v26.2.0 (Current)](https://nodejs.org/en/blog/release/v26.2.0) — New Current-line release (not read: fetch limit).
- [Node.js v24.16.0 (LTS)](https://nodejs.org/en/blog/release/v24.16.0) — New LTS-line release (not read: fetch limit).
- [npm 12.0.0 prerelease](https://github.com/npm/cli/releases/tag/v12.0.0-pre.0.0) — First prerelease of the next npm major (not read: fetch limit).
- [Apache ECharts 6.1](https://github.com/apache/echarts/releases/tag/6.1.0) — New release of the charting library; [demos](https://echarts.apache.org/examples/en/index.html) (not read: fetch limit).

### Articles and videos

- [Chrome previews declarative partial updates](https://developer.chrome.com/blog/declarative-partial-updates) — Two experimental API sets in Chrome 148 for out-of-order HTML: `<template for>` inside the document and `setHTML`/`streamHTML` for dynamic insertion (not read: fetch limit).
- [html-setters-polyfill](https://github.com/GoogleChromeLabs/html-setters-polyfill) and [template-for-polyfill](https://github.com/GoogleChromeLabs/template-for-polyfill) — Polyfills for the two partial-update APIs (not read: fetch limit).
- [Optimizing our build times by migrating from webpack to Rspack (Yelp)](https://engineeringblog.yelp.com/2026/05/optimizing-our-build-times-by-migrating-from-webpack-to-rspack.html) — How Yelp halved build times with Rspack and what barrel files and re-exports cost them (not read: fetch limit).
- [Mini Shai-Hulud: compromised AntV npm packages enable CI/CD credential theft (Microsoft)](https://www.microsoft.com/en-us/security/blog/2026/05/20/mini-shai-hulud-compromised-antv-npm-packages-enable-ci-cd-credential-theft/) — Microsoft Defender's detailed post-mortem of the latest npm supply-chain worm (not read: fetch limit).
- [Mini Shai-Hulud strikes again: 314 npm packages compromised (SafeDep)](https://safedep.io/mini-shai-hulud-strikes-again-314-npm-packages-compromised/) — SafeDep's write-up of the same campaign and its scale (not read: fetch limit).
- [AI-assisted engineers are burning out: is this fine? (Evil Martians)](https://evilmartians.com/chronicles/ai-assisted-engineers-are-burning-out-is-this-fine) — On the downsides of AI-assisted coding and how to avoid burning out (not read: fetch limit).
- [A simple clustering algorithm for lists (Cassidy Williams)](https://cassidoo.co/post/clustering-tiles/) — A small, fun algorithm for grouping list items (not read: fetch limit).
- [Tagged templates (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals#tagged_templates) — MDN reference used in the crossword tips (not read: fetch limit).

### Code and tools

- [Deno 2.8](https://deno.com/blog/v2.8#new-subcommands) — Node.js compatibility rises from 42% to 76.4%, big [performance gains](https://deno.com/blog/v2.8#performance), and no more `npm:` prefix needed when adding packages (not read: fetch limit).
- [atproto TypeScript SDK upgrades](https://atproto.com/blog/ts-sdk-upgrades) — Every `@atproto` package rebuilt and now shipped as ESM (not read: fetch limit).
- [Node.js userland migrations](https://nodejs.org/learn/getting-started/userland-migrations) — Node.js docs on its official codemods, including [axios-to-whatwg-fetch](https://app.codemod.com/registry/@nodejs/axios-to-whatwg-fetch) (not read: fetch limit).

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — 11.15.0 adds staged publishing; 12.0 prerelease out · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — 11.3 adds `pnpm stage`, `trustLockfile` and native pkg/repo/set-script commands · area: build-tooling
- [Deno](https://github.com/denoland/deno) — 2.8 reaches 76.4% Node.js compatibility and drops the `npm:` prefix requirement · area: runtime
- [Node.js](https://nodejs.org/) — v26.2.0 Current and v24.16.0 LTS released · area: runtime
- [storybook](https://www.npmjs.com/package/storybook) — 10.4 adds TanStack React support and agent-driven setup · area: frontend-ui
- [echarts](https://www.npmjs.com/package/echarts) — Apache ECharts 6.1 charting library · area: frontend-ui
- [Rspack](https://rspack.rs/) — Rust-based webpack-compatible bundler; Yelp halved builds with it · area: build-tooling
- [docx](https://www.npmjs.com/package/docx) — 9.7; generate Word .docx files on client or server, with 100+ [examples](https://github.com/dolanmiu/docx/tree/master/demo) · area: utilities
- [tinykeys](https://www.npmjs.com/package/tinykeys) — 4.0; tiny modern keybinding library · area: frontend-ui
- [axios-to-whatwg-fetch codemod](https://app.codemod.com/registry/@nodejs/axios-to-whatwg-fetch) — Official Node.js codemod that rewrites Axios calls to Fetch · area: http-networking
- [hot-updater](https://hot-updater.dev/) — Self-hosted over-the-air updates for React Native apps without app store resubmission · area: devops-infra
- [Perspective](https://github.com/perspective-dev/perspective) — 4.5; analytics and data-viz component for large and streaming datasets · area: frontend-ui
- [Partytown](https://partytown.qwik.dev/) — 0.14.0; moves heavy third-party scripts into Web Workers · area: frontend-ui
- [kysely](https://www.npmjs.com/package/kysely) — 0.29.0 of the type-safe SQL query builder · area: databases-orms
- [Svader](https://github.com/sockmaster27/svader) — 1.0; GPU-rendered Svelte components · area: frontend-ui

## Worth learning next

- Turn on staged publishing and trusted publishing for any packages you own, and use the `--allow-*` install flags in CI.
- Try the Axios-to-fetch codemod on a Node.js service and compare error handling (fetch does not reject on HTTP error statuses).

## Source

- Issue on the web: https://javascriptweekly.com/issues/787
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e657a43af56698)
