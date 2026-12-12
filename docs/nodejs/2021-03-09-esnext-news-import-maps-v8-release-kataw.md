---
title: "ES.next News: Import maps; shorter V8 release cycle; Kataw tool chain for JS and TS; loops and async/await; front-end bundlers; Test262"
source: "ES.next News"
date: 2021-03-09
topic: nodejs
tags: [esnext-news, javascript, import-maps, v8, async-await, bundlers]
link: ""
gmail_thread: "178175799e5140c9"
---

## Summary

Import maps landed in Chrome and JSPM launched a CDN built around them, while V8 cut its release cycle from six weeks to four. The issue also covers the Kataw JS/TS tool chain, how async/await behaves inside loops, a tour of frontend bundlers and how the Test262 conformance suite is organised.

## Key takeaways

- Import maps let the browser resolve bare specifiers like `import "lodash"` to URLs, so ES modules can be used without a bundler; Chrome now supports them.
- JSPM offers a CDN and generator for import maps, serving npm packages as browser-ready ES modules.
- V8 now ships a new release every 4 weeks instead of 6, matching Chrome's faster schedule.
- Kataw aims to be one tool chain for JavaScript and TypeScript: transpiler, pretty-printer, linter, minifier and more.
- `await` inside `for` and `for...of` loops runs steps one after another, while callbacks passed to `forEach` and `map` do not wait; use `for...of` or `Promise.all` depending on whether you want sequence or concurrency.
- Test262 is the official ECMAScript conformance test suite that engines run to check spec compliance.

## Links

- [Import maps: now supported by Chrome and a new CDN](https://jspm.org/import-map-cdn) — JSPM announces a CDN for import maps alongside Chrome shipping support. (summary from the issue)
- [V8's release cycle is now 4 weeks long](https://v8.dev/blog/faster-releases) — V8 blog post on moving from a six-week to a four-week release cadence. (summary from the issue)
- [Kataw: tool chain for JavaScript and TypeScript](https://github.com/kataw/kataw) — Repo for a JS/TS tool chain covering transpiling, pretty-printing, linting and minifying. (summary from the issue)
- [JavaScript async and await in loops](https://zellwk.com/blog/async-await-in-loops/) — Zell Liew explains how `await` behaves in different kinds of loops. (summary from the issue)
- [Through the pipeline: An exploration of front-end bundlers](https://dev.to/walpolea/through-the-pipeline-an-exploration-of-front-end-bundlers-ea1) — A comparison of frontend bundlers and how they fit into a build pipeline. (summary from the issue)
- [Test262 (the ECMAScript test suite) inside-out](https://bocoup.com/blog/test262-inside-out) — Bocoup's look at how the ECMAScript conformance suite is structured. (summary from the issue)

## Packages and tools

- [JSPM](https://jspm.org/) — Import map generator and CDN for loading npm packages as native ES modules. · area: build-tooling
- [Kataw](https://github.com/kataw/kataw) — JavaScript and TypeScript tool chain (transpiler, pretty-printer, linter, minifier). · area: build-tooling
- [Test262](https://github.com/tc39/test262) — Official ECMAScript conformance test suite. · area: testing
- [V8](https://v8.dev/) — JavaScript engine; release cycle shortened to 4 weeks. · area: runtime

## Worth learning next

- Controlled concurrency for async loops (p-limit, `Promise.allSettled`).
- How Node.js resolves bare specifiers compared with browser import maps.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178175799e5140c9)
