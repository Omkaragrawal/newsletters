---
title: "ES.next News: Bundler comparison; RxJS; JS parser; V8 release v8.4; open-source projects"
source: "ES.next News"
date: 2020-07-07
topic: nodejs
tags: [esnext-news, javascript, bundlers, v8, open-source]
link: ""
gmail_thread: "173296acbeb52a0d"
---

## Summary

A short issue led by Tooling.Report's side-by-side comparison of Browserify, Parcel, Rollup and webpack. It also points to Ben Lesh's reflections on RxJS and observables, a new ES2021 parser written in TypeScript, the V8 8.4 release and an interview about maintaining large open-source projects.

## Key takeaways

- Tooling.Report (from the Chrome team) compares Browserify, Parcel, Rollup and webpack feature by feature, which helps when choosing or switching bundlers.
- V8 8.4 ships weak references and finalizers (`WeakRef`, `FinalizationRegistry`) plus private methods and accessors.
- Escaya is a JavaScript parser covering ES2021, written in TypeScript.
- RxJS's lead maintainer looks back on observables and reactive programming, including what he regrets about how they spread.
- Two long-time open-source maintainers discuss the practical side of looking after large open-source projects.

## Links

- [Tooling.Report: comparison of Browserify, Parcel, Rollup, webpack](https://bundlers.tooling.report/) — A Chrome-team site that tests the major bundlers against the same set of features and shows which ones each handles. (summary from the issue)
- [RxJS: observables, reactive programming, and regret](https://dev.to/benlesh/observables-reactive-programming-and-regret-4jm6) — Ben Lesh's personal look back at observables and RxJS and what he would do differently. (summary from the issue)
- [Escaya: JavaScript parser (ES2021) written in TypeScript](https://github.com/escaya/escaya) — The repo for a parser that handles ES2021 syntax, implemented in TypeScript. (summary from the issue)
- [V8 release v8.4](https://v8.dev/blog/v8-release-84) — V8 release post; the new JavaScript features are weak references with finalizers and private methods and accessors. (summary from the issue)
- [The maintenance of large open-source projects (interview with V. Agafonkin and B. Belder)](https://www.welcometothejungle.com/en/articles/btc-discussion-open-source-maintenance) — An interview with two long-time maintainers about what it takes to keep big open-source projects going. (summary from the issue)

## Packages and tools

- [Tooling.Report](https://bundlers.tooling.report/) — Feature comparison site for JavaScript bundlers. · area: build-tooling
- [browserify](https://www.npmjs.com/package/browserify) — CommonJS bundler for the browser, one of the four compared. · area: build-tooling
- [parcel](https://www.npmjs.com/package/parcel) — Zero-config bundler, one of the four compared. · area: build-tooling
- [rollup](https://www.npmjs.com/package/rollup) — ES module bundler, one of the four compared. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Module bundler, one of the four compared. · area: build-tooling
- [rxjs](https://www.npmjs.com/package/rxjs) — Reactive programming library built on observables. · area: utilities
- [Escaya](https://github.com/escaya/escaya) — ES2021 JavaScript parser written in TypeScript. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript engine; 8.4 adds WeakRef/finalizers and private methods and accessors. · area: runtime

## Worth learning next

- Compare how your bundler handles code splitting and tree-shaking using the Tooling.Report test cases.
- Learn when `WeakRef` and `FinalizationRegistry` are appropriate and why they should be used sparingly.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/173296acbeb52a0d)
