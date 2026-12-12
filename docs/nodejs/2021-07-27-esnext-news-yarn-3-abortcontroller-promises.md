---
title: "ES.next News: Yarn 3.0; AbortController and AbortSignal; then(f,f) vs then(f).catch(f); Spring Cleaning MDN"
source: "ES.next News"
date: 2021-07-27
topic: nodejs
tags: [esnext-news, javascript, package-managers, abortcontroller, promises, mdn]
link: ""
gmail_thread: "17ae81afad0b4589"
---

## Summary

The last issue before a summer break until late September. It covers the Yarn 3.0 release, James Snell on cancelling async work in Node.js with AbortController and AbortSignal, a comparison of `then(f, f)` and `then(f).catch(f)` for promises, and MDN moving its content from a wiki to GitHub.

## Key takeaways

- Yarn 3.0 focuses on performance, uses esbuild in its tooling and improves its patch support.
- In Node.js, many async APIs (timers, fs, events, http) accept an `AbortSignal` via a `signal` option, so one `AbortController` can cancel several operations.
- `promise.then(f, f)` does not catch errors thrown by the success handler itself, while `promise.then(f).catch(f)` does; pick the form deliberately.
- MDN's content is now managed in a GitHub repository instead of a wiki, so corrections go through pull requests.
- The newsletter paused until late September 2021.

## Links

- [Yarn 3.0: performances, esbuild, better patches, and more](https://dev.to/arcanis/yarn-3-0-performances-esbuild-better-patches-e07) — Maël Nison's release post for Yarn 3.0 and its main changes. (summary from the issue)
- [Using AbortSignal in Node.js](https://www.nearform.com/blog/using-abortsignal-in-node-js/) — James Snell explains how to cancel asynchronous operations in Node.js with AbortController and AbortSignal. (summary from the issue)
- [JavaScript Promises: then(f,f) vs then(f).catch(f)](https://dmitripavlutin.com/javascript-promises-then-vs-then-catch/) — Dmitri Pavlutin explains how the two ways of attaching an error handler to a promise differ. (summary from the issue)
- [Spring Cleaning MDN: Part 1](https://hacks.mozilla.org/2021/07/spring-cleaning-mdn-part-1/) — Mozilla describes moving MDN's content management from a wiki to GitHub. (summary from the issue)

## Packages and tools

- [yarn](https://www.npmjs.com/package/yarn) — Package manager; 3.0 brings performance work, esbuild in its tooling and better patches. · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast JavaScript bundler, now used in Yarn 3.0. · area: build-tooling

## Worth learning next

- Add `signal` support to your own async Node.js APIs so callers can cancel them.
- Review promise error handling in existing code for `then(f, f)` patterns.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ae81afad0b4589)
