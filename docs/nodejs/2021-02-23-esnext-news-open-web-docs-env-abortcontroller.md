---
title: "ES.next News: Open Web Docs; environment variables; AbortController; memory leaks; super property access in V8"
source: "ES.next News"
date: 2021-02-23
topic: nodejs
tags: [esnext-news, javascript, environment-variables, abortcontroller, memory-leaks, v8]
link: ""
gmail_thread: "177cf3ea08bf34c8"
---

## Summary

Samsung Internet explains why it helped create Open Web Docs, and Nicholas Zakas introduces Env, a small library for reading environment variables safely. The issue also covers removing event listeners with AbortController, debugging memory leaks in production Node.js apps, and V8's faster `super` property access.

## Key takeaways

- Env (`@humanwhocodes/env`) wraps environment variables so a missing required variable throws a clear error instead of silently being `undefined`.
- Passing an AbortController's `signal` to `addEventListener` lets one `abort()` call remove many listeners at once, with no need to keep references to handler functions.
- Production memory leaks in Node.js can be tracked down by taking heap snapshots over time and comparing which objects keep growing.
- V8 made `super.x` lookups fast by giving them inline caches like ordinary property access.
- Open Web Docs is backed by several browser and platform companies, Samsung among them, to fund MDN and other docs.

## Links

- [We helped to create “Open Web Docs”. So what is it?](https://medium.com/samsung-internet-dev/docs-help-make-the-web-open-63c654064064) — Samsung Internet's explanation of the Open Web Docs collective and why it backs it. (summary from the issue)
- [Introducing Env: a better way to read environment variables in JavaScript](https://humanwhocodes.com/blog/2021/02/introducing-env-javascript-environment-variables/) — Nicholas Zakas presents his Env library for reading and validating environment variables. (summary from the issue)
- [Using AbortController as an Alternative for Removing Event Listeners](https://css-tricks.com/using-abortcontroller-as-an-alternative-for-removing-event-listeners/) — CSS-Tricks article on using an abort signal to remove event listeners. (summary from the issue)
- [Debugging memory leaks in production JavaScript applications](https://www.jackhoy.com/web-applications/2020/10/21/debugging-memory-leaks-in-nodejs.html) — Jack Hoy walks through finding memory leaks in a production Node.js app. (summary from the issue)
- [Super fast `super` property access in V8](https://v8.dev/blog/fast-super) — V8 blog post on speeding up property lookups through `super`. (summary from the issue)

## Packages and tools

- [@humanwhocodes/env](https://www.npmjs.com/package/@humanwhocodes/env) — Library for reading environment variables with clear errors for missing required ones. · area: utilities
- [V8](https://v8.dev/) — JavaScript engine; `super` property access now uses inline caches. · area: runtime

## Worth learning next

- Heap snapshots and `--inspect` for diagnosing memory growth in Node services.
- Using AbortSignal for cancellation in Node APIs (fetch, timers, streams, events).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/177cf3ea08bf34c8)
