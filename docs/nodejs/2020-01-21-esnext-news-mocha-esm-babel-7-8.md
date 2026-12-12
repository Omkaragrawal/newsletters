---
title: "ES.next News: Mocha with ESM support; Babel 7.8.0; generators and iterators visualized; ECMAScript archives; pipeline operator; TC39 explained"
source: "ES.next News"
date: 2020-01-21
topic: nodejs
tags: [esnext-news, javascript, es-modules, testing, babel, tc39]
link: ""
gmail_thread: "16fc87d6548f54db"
---

## Summary

Mocha published an experimental build that runs test files as native ES modules on Node.js, and Babel 7.8.0 added ECMAScript 2020 support and `.mjs` config files. The issue also points to a visual explainer of generators and iterators, the newly public ECMAScript archives, an article on the pipeline operator, and a talk on how TC39 works.

## Key takeaways

- `mocha@7.0.0-esm1` is an experimental Mocha release that can load native ES module test files on Node.js.
- Babel 7.8.0 enables ECMAScript 2020 features, accepts `.mjs` configuration files and improves `@babel/cli`.
- Ecma published its ECMAScript archives covering 1996–2015, many of them never public before.
- The proposed pipeline operator lets you write a sequence of function calls left to right instead of nesting them or relying on method chains.
- TC39 explained its process and how outsiders can take part in a 21-minute dotJS talk.

## Links

- [mocha@7.0.0-esm1: native ES modules on Node.js](https://github.com/mochajs/mocha/pull/4038#issuecomment-573664595) — The Mocha pull request comment announcing an experimental release that supports native ES modules on Node.js. (summary from the issue)
- [Babel 7.8.0](https://babeljs.io/blog/2020/01/11/7.8.0) — Babel's release post covering ECMAScript 2020 support, `.mjs` config files and `@babel/cli` improvements. (summary from the issue)
- [JavaScript visualized: generators and iterators](https://dev.to/lydiahallie/javascript-visualized-generators-and-iterators-e36) — An illustrated walkthrough of how generators and iterators work. (summary from the issue)
- [ECMAScript archives: ECMAScript development 1996–2015](https://www.ecma-international.org/archive/ecmascript/) — Ecma's archive of standards documents from two decades of ECMAScript work, many newly made public. (summary from the issue)
- [Breaking chains with pipelines in modern JavaScript](https://www.wix.engineering/post/breaking-chains-with-pipelines-in-modern-javascript) — A Wix Engineering article on the proposed pipeline operator as an alternative to method chaining. (summary from the issue)
- [TC39: How we work, what we are working on, and how you can get involved](https://www.dotconferences.com/2019/12/daniel-ehrenberg-how-tc39-works) — A 21-minute talk by Daniel Ehrenberg on TC39's process, current work and ways to contribute. (summary from the issue)

## Packages and tools

- [mocha](https://www.npmjs.com/package/mocha) — Test framework; experimental 7.0.0-esm1 runs native ES module tests on Node.js. · area: testing
- [Babel](https://babeljs.io/) — JavaScript compiler; 7.8.0 adds ECMAScript 2020, .mjs config files and @babel/cli improvements. · area: build-tooling

## Worth learning next

- Running a test suite as native ESM in Node.js and what breaks with mocks.
- How proposals move through the TC39 stages.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16fc87d6548f54db)
