---
title: "ES.next News: JS toolchain Rome; AVA 3.4.0; JS Engine based on ES standard; Source maps in Node.js; interview with TC39 delegate J. Harband"
source: "ES.next News"
date: 2020-03-03
topic: nodejs
tags: [esnext-news, javascript, build-tooling, testing, source-maps, tc39]
link: ""
gmail_thread: "170a0ff69867e268"
---

## Summary

The lead item is a first look at Rome, Sebastian McKenzie's experimental all-in-one JavaScript toolchain. The issue also covers AVA 3.4.0 with ES module test files, Engine262 (the ECMAScript spec implemented in JavaScript), source map support in Node.js, and a podcast interview with TC39 delegate Jordan Harband.

## Key takeaways

- Rome, from the creator of Yarn and Babel, bundles a compiler, linter, formatter, bundler and test framework in one experimental toolchain.
- AVA 3.4.0 can run ES module test files.
- Engine262 implements ECMA-262 in JavaScript, which makes it a handy way to try proposals and check spec behaviour.
- Node.js can now apply source maps to stack traces, so errors in transpiled code point back to the original TypeScript or Babel source.
- The TC39er.us podcast interviews Jordan Harband about his work as a TC39 delegate.

## Links

- [Rome, a new JavaScript toolchain](https://jasonformat.com/rome-javascript-toolchain/) — Jason Miller's first look at Rome, an experimental toolchain covering compiling, linting, formatting, bundling and testing. (summary from the issue)
- [Rome repository](https://github.com/facebookexperimental/rome) — The GitHub repo for Rome mentioned in the item. (summary from the issue)
- [AVA 3.4.0 release](https://github.com/avajs/ava/releases/tag/v3.4.0) — AVA release that adds support for ES module test files, among other changes. (summary from the issue)
- [Engine262](https://github.com/engine262/engine262) — An implementation of the ECMAScript standard written in JavaScript. (summary from the issue)
- [Source maps in Node.js](https://medium.com/the-node-js-collection/source-maps-in-node-js-5d0abe6ac34b) — Benjamin Coe explains Node.js's built-in source map support. (summary from the issue)
- [Interview with TC39 delegate Jordan Harband](https://tc39er.us/posts/episode-2-jordan-harband/) — A 30-minute audio episode with Jordan Harband on standards work in TC39. (summary from the issue)

## Packages and tools

- [Rome](https://github.com/facebookexperimental/rome) — Experimental all-in-one JS toolchain: compiler, linter, formatter, bundler and test runner. · area: build-tooling
- [ava](https://github.com/avajs/ava) — Test runner; 3.4.0 supports ES module test files. · area: testing
- [engine262](https://github.com/engine262/engine262) — ECMAScript engine written in JavaScript, following the spec closely. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime with built-in source map support for stack traces. · area: runtime

## Worth learning next

- `--enable-source-maps` in Node.js for readable stack traces from TypeScript builds.
- Using a spec-level engine like Engine262 to test edge cases of language features.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/170a0ff69867e268)
