---
title: "ES.next News: ES2021 officially standardized; Temporal date time API; asynchronous context tracking; using webpack with esbuild; canceling…"
source: "ES.next News"
date: 2021-06-29
topic: nodejs
tags: [esnext-news, javascript, ecmascript-2021, temporal, async-context, esbuild]
link: ""
gmail_thread: "17a57e8e605916a7"
---

## Summary

Ecma International approved ECMAScript 2021 as an official standard. The issue also covers getting started with the Temporal date-time API, Node.js's new documentation for asynchronous context tracking, using esbuild inside webpack, cancelling pending `fetch()` requests and a JS Party episode on testing with Angie Jones.

## Key takeaways

- ECMAScript 2021 is now an official Ecma standard, with `replaceAll`, `Promise.any`, logical assignment operators, `WeakRef` and numeric separators.
- Temporal splits date-time handling into clear immutable types such as `Temporal.PlainDate`, `Temporal.Instant` and `Temporal.ZonedDateTime`.
- Node.js 16.4 documents asynchronous context tracking (`AsyncLocalStorage` and `AsyncResource`) on its own page; it is the way to carry request-scoped data like request IDs across async calls.
- You don't have to choose between webpack and esbuild: esbuild can do the transpiling and minifying inside a webpack build to make it faster.
- Cancel stale `fetch()` calls with an `AbortController` so slow responses can't overwrite newer data.

## Links

- [ECMAScript 2021 is officially a standard now](https://www.ecma-international.org/news/ecma-international-approves-new-standards-4/) — Ecma International's announcement approving new standards, including ECMAScript 2021. (summary from the issue)
- [Temporal: getting started with JavaScript's new date time API](https://2ality.com/2021/06/temporal-api.html) — Axel Rauschmayer's introduction to the Temporal API. (summary from the issue)
- [New in Node.js: asynchronous context tracking](https://nodejs.org/dist/v16.4.0/docs/api/async_context.html) — The Node.js 16.4 docs page on asynchronous context tracking. (summary from the issue)
- [webpack or esbuild: Why not both?](https://blog.logrocket.com/webpack-or-esbuild-why-not-both/) — John Reilly shows how to speed up webpack builds by using esbuild within them. (summary from the issue)
- [How to cancel pending fetch() requests](https://css-tricks.com/how-to-cancel-pending-api-requests-to-show-correct-data/) — CSS-Tricks on cancelling in-flight API requests so the right data is shown. (summary from the issue)
- [JS Party Podcast: Testing testing 1 2 3 with Angie Jones](https://changelog.com/jsparty/181) — A 58-minute JS Party episode about testing with Angie Jones. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.4 documents asynchronous context tracking (AsyncLocalStorage, AsyncResource). · area: runtime
- [webpack](https://www.npmjs.com/package/webpack) — Module bundler that can use esbuild internally for faster builds. · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast bundler and minifier used inside webpack in the article. · area: build-tooling

## Worth learning next

- Request-scoped logging and tracing in Node with AsyncLocalStorage.
- Passing AbortSignal through Node service layers (fetch, database clients, timers).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17a57e8e605916a7)
