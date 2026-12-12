---
title: "ES.next News: Prettier 2.2; automating development; ESM-CJS interop; weak dependencies; JS git implementation"
source: "ES.next News"
date: 2020-11-24
topic: nodejs
tags: [esnext-news, prettier, es-modules, commonjs, dependencies, git]
link: ""
gmail_thread: "175fa64e0b65a3de"
---

## Summary

Prettier 2.2 adds new JavaScript parsers, TypeScript 4.1 support and ESM standalone bundles. The issue also covers automating away JavaScript development pain, a test page comparing how tools handle ES module and CommonJS interop, Lea Verou's case for weak dependencies, and isomorphic-git.

## Key takeaways

- Prettier 2.2 supports TypeScript 4.1, adds new JavaScript parsers and ships standalone bundles as ES modules.
- The ESM-CJS interop test shows how bundlers and runtimes differ when ES modules import CommonJS and the reverse, a common source of `default` export bugs.
- Lea Verou argues for "weak dependencies", where a library uses another package only if the app already has it.
- isomorphic-git is a pure JavaScript Git implementation that runs in Node.js and browsers.
- Automating repetitive development chores (linting, formatting, releases) reduces day-to-day friction.

## Links

- [Prettier 2.2: new JavaScript parsers, TS 4.1 and ESM standalone bundles](https://prettier.io/blog/2020/11/20/2.2.0.html) — Prettier's release post for 2.2 with its new parsers, TypeScript 4.1 support and ESM bundles. (summary from the issue)
- [Automating JavaScript development pain away](https://dev.to/kwelch/automating-the-pain-away-bnb) — An article on automating repetitive parts of JavaScript development. (summary from the issue)
- [ES module-CommonJS interop test](https://sokra.github.io/interop-test/) — A test page by webpack's creator comparing how tools handle imports between ES modules and CommonJS. (summary from the issue)
- [The case for weak dependencies in JavaScript](https://lea.verou.me/2020/11/the-case-for-weak-dependencies-in-js/) — Lea Verou argues for dependencies that are used only when already present in the app. (summary from the issue)
- [isomorphic-git: pure JavaScript implementation of Git for Node.js and browsers](https://github.com/isomorphic-git/isomorphic-git) — The repo for a Git implementation written in JavaScript that works in Node.js and the browser. (summary from the issue)

## Packages and tools

- [prettier](https://www.npmjs.com/package/prettier) — Code formatter; 2.2 adds new JS parsers, TypeScript 4.1 and ESM standalone bundles. · area: build-tooling
- [isomorphic-git](https://github.com/isomorphic-git/isomorphic-git) — Pure JavaScript Git implementation for Node.js and browsers. · area: utilities

## Worth learning next

- Check how your Node.js version and bundler resolve `default` when ESM imports a CommonJS module.
- Look at optional peer dependencies as a way to support integrations without forcing installs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175fa64e0b65a3de)
