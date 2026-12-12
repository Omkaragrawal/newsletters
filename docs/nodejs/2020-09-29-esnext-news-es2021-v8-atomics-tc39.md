---
title: "ES.next News: ES2021; JS objects in V8; Atomics.waitAsync(); TC39 meeting"
source: "ES.next News"
date: 2020-09-29
topic: nodejs
tags: [esnext-news, javascript, ecmascript-2021, v8, tc39]
link: ""
gmail_thread: "174da00e03c76a89"
---

## Summary

The issue leads with a feature watch for ECMAScript 2021 and two V8 deep dives: slack tracking, which manages spare space reserved in objects, and `Atomics.waitAsync()`, which lets the main thread wait on shared memory without blocking. It ends with notes from the September 2020 TC39 meeting.

## Key takeaways

- ECMAScript 2021 was shaping up with features such as logical assignment operators, numeric separators, `String.prototype.replaceAll()`, `Promise.any()` and WeakRefs.
- V8's slack tracking reserves extra in-object space when objects are created, then shrinks it once it learns how big objects of that shape really get.
- `Atomics.waitAsync()` is an async version of `Atomics.wait()` that resolves when another thread calls `Atomics.notify()`, so it can be used on the main thread.
- The September 2020 TC39 meeting update summarises which proposals moved stages.

## Links

- [Feature watch: ECMAScript 2021](https://2ality.com/2020/09/ecmascript-2021.html) — Axel Rauschmayer's overview of the features expected in ECMAScript 2021. (summary from the issue)
- [V8: slack tracking](https://v8.dev/blog/slack-tracking) — V8 blog post on how the engine manages storage space reserves inside objects. (summary from the issue)
- [Atomics.waitAsync(): waiting for Atomics.notify() on the main thread](https://v8.dev/features/atomics) — V8 feature explainer for non-blocking waiting on shared memory from the main thread. (summary from the issue)
- [Updates from September 2020 meeting of TC39](https://dev.to/hemanth/updates-from-78th-meeting-of-tc39-2cbm) — A summary of proposal progress at the 78th TC39 meeting. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; covered for slack tracking and the new Atomics.waitAsync(). · area: runtime

## Worth learning next

- Learn how hidden classes and object shapes affect performance in V8.
- Try `SharedArrayBuffer` with `Atomics` in Node.js worker threads.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/174da00e03c76a89)
