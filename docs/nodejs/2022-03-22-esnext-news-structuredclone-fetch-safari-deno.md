---
title: "ES.next News: StructuredClone(); fetch() in Node.js core; Safari 15.4; Deno 1.20"
source: "ES.next News"
date: 2022-03-22
topic: nodejs
tags: [esnext-news, structuredclone, fetch, deno, nodejs]
link: ""
gmail_thread: "17fb1fb995bd11ae"
---

## Summary

This issue is about web APIs and new language features spreading across platforms: deep cloning with `structuredClone()` (in Node.js since v17.0.0) and `fetch()` arriving in Node.js core (v17.5+). Safari 15.4 ships `findLast()`, `findLastIndex()`, `.at()` and `Object.hasOwn()`, and Deno 1.20 adds `deno bench`, `deno task` and import maps in config files.

## Key takeaways

- `structuredClone()` deeply copies values; it is not part of ECMAScript but is available on most platforms, including Node.js v17.0.0+.
- The Fetch API is also not ECMAScript but is now on most platforms; Node.js supports it from v17.5 (behind a flag at first).
- Safari 15.4 adds `Array.prototype.findLast()` and `findLastIndex()`, the `.at()` method for strings, arrays and typed arrays, and `Object.hasOwn()`.
- Deno 1.20 adds `deno bench` for benchmarks written like tests and `deno task` for running tasks defined in deno.json, similar to package.json scripts.
- Import maps can now be set in Deno's config file instead of the `--import-map` flag; Deno 1.20 also moves to TypeScript 4.6 and V8 10.0.

## Links

- [Deep clone values with structuredClone()](https://simonplend.com/deep-clone-values-with-structuredclone/) — Simon Plenderleith explains deep copying with `structuredClone()` and its availability in Node.js v17+. (summary from the issue)
- [structuredClone() browser compatibility (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/structuredClone#browser_compatibility) — MDN's compatibility table showing which platforms support `structuredClone()`. (summary from the issue)
- [fetch() in Node.js core: Why you should care](https://fusebit.io/blog/node-fetch/) — A Fusebit post on Node.js v17.5+ supporting the Fetch API and why a built-in fetch is useful. (summary from the issue)
- [Fetch API browser compatibility (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API#browser_compatibility) — MDN's compatibility table for the Fetch API across platforms. (summary from the issue)
- [New WebKit features in Safari 15.4](https://webkit.org/blog/12445/new-webkit-features-in-safari-15-4/) — WebKit's release post for Safari 15.4, including its new JavaScript features. (summary from the issue)
- [Proposal: Array find from last](https://github.com/tc39/proposal-array-find-from-last) — The TC39 proposal repo for `findLast()` and `findLastIndex()`. (summary from the issue)
- [Array.prototype.at() (JavaScript for impatient programmers)](https://exploringjs.com/impatient-js/ch_arrays.html#Array.prototype.at) — Book section on the `.at()` method, which accepts negative indices. (summary from the issue)
- [Object.hasOwn() (JavaScript for impatient programmers)](https://exploringjs.com/impatient-js/ch_objects.html#Object.hasOwn) — Book section on `Object.hasOwn()`, a safer replacement for `hasOwnProperty`. (summary from the issue)
- [Deno 1.20](https://deno.com/blog/v1.20) — Release post for Deno 1.20 with `deno bench`, `deno task`, import maps in config files, TypeScript 4.6 and V8 10.0. (summary from the issue)
- [Deno configuration file](https://deno.land/manual/getting_started/configuration_file) — Deno manual page on deno.json/deno.jsonc, where tasks and import maps are now defined. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime with `structuredClone()` since v17.0.0 and `fetch()` since v17.5. · area: runtime
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.20 adds `deno bench`, `deno task` and import maps in config files. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript compiler; Deno 1.20 ships TypeScript 4.6. · area: build-tooling

## Worth learning next

- Replace JSON.parse(JSON.stringify(x)) deep copies with `structuredClone()` and learn which types it can't clone.
- Compare `deno task` with npm scripts for running project commands.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17fb1fb995bd11ae)
