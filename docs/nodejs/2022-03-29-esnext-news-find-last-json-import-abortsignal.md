---
title: "ES.next News: Searching Arrays backwards; importing JSON; AbortSignal.timeout(); parceljs; MDN Plus"
source: "ES.next News"
date: 2022-03-29
topic: nodejs
tags: [esnext-news, ecmascript-proposals, esm, abortsignal, parcel]
link: ""
gmail_thread: "17fd5d116ef5e7d7"
---

## Summary

The issue covers the proposal for searching arrays from the end with `.findLast()` and `.findLastIndex()`, importing JSON in ES modules on Node.js, and cancelling slow async work with `AbortSignal.timeout()`. It also notes Parcel 2.4.0 making Parcel CSS its default CSS processor, and Mozilla's launch of MDN Plus, a paid tier of MDN Web Docs.

## Key takeaways

- `.findLast()` and `.findLastIndex()` search arrays and typed arrays from end to start, the reverse of `.find()` and `.findIndex()`.
- From Node.js v17 (being backported to v16), JSON files can be imported in ES modules with an import assertion: `import pkg from "./package.json" assert { type: "json" };`.
- `AbortSignal.timeout(ms)` is a built-in way in Node.js to cancel an async operation, such as a slow HTTP request, after a set time.
- Parcel 2.4.0 uses Parcel CSS as its default CSS transformer and minifier.
- MDN Plus adds notifications, collections and offline mode for USD 5 or 10 a month (free MDN Core tier available); it launched in the USA and Canada first, and the free docs stay unchanged.

## Links

- [ECMAScript proposal: searching Arrays from end to start via .findLast() and .findLastIndex()](https://2ality.com/2022/03/array-find-last.html) — A 2ality explanation of the proposal for reverse search methods on arrays and typed arrays. (summary from the issue)
- [Import JSON in ES modules on Node.js](https://simonplend.com/import-json-in-es-modules/) — Simon Plenderleith shows how to import JSON files in ESM on Node.js v17+ using an import assertion. (summary from the issue)
- [Import assertions (2ality)](https://2ality.com/2021/01/import-assertions.html) — Background post on the import-assertion syntax used for JSON modules. (summary from the issue)
- [Automatically cancel async operations with AbortSignal.timeout()](https://simonplend.com/automatically-cancel-async-operations-with-abortsignal-timeout/) — How to use `AbortSignal.timeout()` in Node.js to abort async work after a timeout, for example slow HTTP requests. (summary from the issue)
- [Parcel v2.4.0](https://parceljs.org/blog/v2-4-0/) — Parcel's release post making Parcel CSS the default CSS transformer and minifier, with new Parcel CSS features. (summary from the issue)
- [Introducing MDN Plus: Make MDN your own](https://hacks.mozilla.org/2022/03/introducing-mdn-plus-make-mdn-your-own/) — Mozilla announces MDN Plus, its paid subscription with notifications, collections and offline mode, plans and availability. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; v17 supports JSON imports in ESM and `AbortSignal.timeout()`. · area: runtime
- [parcel](https://www.npmjs.com/package/parcel) — Zero-config bundler; 2.4.0 makes Parcel CSS the default CSS processor. · area: build-tooling
- [@parcel/css](https://www.npmjs.com/package/@parcel/css) — Rust-based CSS parser, transformer and minifier, now Parcel's default. · area: build-tooling

## Worth learning next

- Add `AbortSignal.timeout()` to outgoing HTTP calls in Node.js services so slow upstreams can't hang requests.
- Learn how import assertions (later import attributes, `with { type: "json" }`) work for JSON modules.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17fd5d116ef5e7d7)
