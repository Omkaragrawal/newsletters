---
title: "ES.next News: ESLint v7.30.0; ESM preloading & integrity; Web Workers in 2021; Object.hasOwn(); checking for private fields;…"
source: "ES.next News"
date: 2021-07-06
topic: nodejs
tags: [esnext-news, javascript, ecmascript-proposals, es-modules, web-workers, eslint]
link: ""
gmail_thread: "17a7bf581681f1ab"
---

## Summary

A short issue with two ECMAScript proposal explainers from 2ality: `Object.hasOwn()` as an easier `hasOwnProperty` check, and ergonomic brand checks for private class fields. It also links the ESLint 7.30.0 release, Guy Bedford on preloading ES modules with integrity checks, a look at Web Workers in 2021 and Jake Archibald on encoding data for POST requests.

## Key takeaways

- `Object.hasOwn(obj, key)` is a static, safer replacement for `Object.prototype.hasOwnProperty.call(obj, key)`; it also works on objects created with `Object.create(null)`.
- Ergonomic brand checks let you write `#field in obj` to test whether an object has a class's private field, without a try/catch around access.
- Both proposals were on track for ES2022, so they are available in modern engines and Node.js 16.9+.
- Preloading ES modules (for example with `modulepreload`) avoids request waterfalls in a module graph, and the post looks at how to keep integrity checks working when you do.
- For POST bodies, pick the encoding deliberately: `URLSearchParams` for url-encoded forms, `FormData` for multipart, and JSON for APIs.
- Web Workers are a practical way to move heavy work off the main thread in browsers.

## Links

- [ESLint v7.30.0 released](https://eslint.org/blog/2021/07/eslint-v7.30.0-released) — The ESLint release post for 7.30.0 with its new features and bug fixes. (summary from the issue)
- [ES Module preloading and integrity](https://guybedford.com/es-module-preloading-integrity) — Guy Bedford on how to preload ES module graphs in the browser and how that interacts with integrity checks. (summary from the issue)
- [The state of Web Workers in 2021](https://www.smashingmagazine.com/2021/06/web-workers-2021/) — Surma looks at where Web Workers stand and why moving work off the main thread is worth it. (summary from the issue)
- [ECMAScript proposal: Accessible Object.prototype.hasOwnProperty()](https://2ality.com/2021/06/object-hasown.html) — Axel Rauschmayer explains the `Object.hasOwn()` proposal and the problems with calling `hasOwnProperty` directly. (summary from the issue)
- [ECMAScript proposal: Ergonomic brand checks for private fields](https://2ality.com/2021/06/private-field-checks.html) — Axel Rauschmayer explains the `#field in obj` syntax for checking whether an object has a private field. (summary from the issue)
- [Encoding and decoding data for POST requests](https://jakearchibald.com/2021/encoding-data-for-post-requests/) — Jake Archibald compares the ways to encode request bodies, such as search parameters and form data, and how to decode them. (summary from the issue)

## Packages and tools

- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 7.30.0 release. · area: build-tooling

## Worth learning next

- Replace `hasOwnProperty.call` patterns with `Object.hasOwn()` in Node 16.9+ code bases.
- Learn when to use `worker_threads` in Node.js, the server-side counterpart of Web Workers.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17a7bf581681f1ab)
