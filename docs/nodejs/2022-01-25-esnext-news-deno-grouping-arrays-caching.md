---
title: "ES.next News: Deno 1.18; grouping arrays; caching and promises"
source: "ES.next News"
date: 2022-01-25
topic: nodejs
tags: [esnext-news, deno, ecmascript-proposals, promises, caching]
link: ""
gmail_thread: "17e92dd3786527b8"
---

## Summary

The lead item is Deno 1.18, which completes the Web Cryptography API, finds `deno.json` config files on its own and shows `Error.cause` in stack traces. The issue also explains the ECMAScript proposal for grouping arrays and a technique for mixing promises with async/await to cache results.

## Key takeaways

- Deno 1.18 finishes its Web Crypto API support, so the full set of `crypto.subtle` operations is available.
- Deno now auto-discovers a `deno.json` (or `deno.jsonc`) configuration file, so you no longer have to pass `--config`.
- `Error.cause` is shown in every Deno stack trace, which makes wrapped errors easier to debug.
- The array-grouping proposal adds `.groupBy()` (returns an object) and `.groupByToMap()` (returns a Map) for splitting an array into groups by a callback's result.
- Caching the promise itself, rather than the resolved value, lets concurrent callers share one in-flight request.

## Links

- [Deno 1.18](https://deno.com/blog/v1.18) — Release post for Deno 1.18: the complete Web Cryptography API, automatic discovery of deno.json, `Error.cause` in all stack traces and other changes. (summary from the issue)
- [ECMAScript proposal: grouping Arrays via .groupBy() and .groupByToMap()](https://2ality.com/2022/01/array-grouping.html) — A 2ality explanation of the proposal for grouping array elements by key into an object or a Map, with examples. (summary from the issue)
- [Mixing promises and async/await for caching in JavaScript](https://www.bennadel.com/blog/4187-mixing-promises-and-async-await-for-caching-purposes-in-javascript.htm) — Ben Nadel shows how storing promises in a cache, combined with async/await, avoids duplicate work for concurrent requests. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.18 completes Web Crypto, auto-discovers deno.json and prints Error.cause in stack traces. · area: runtime

## Worth learning next

- Use promise memoization to deduplicate concurrent calls to the same backend resource in a Node.js service.
- Follow how the array-grouping proposal evolves (it later became `Object.groupBy()` and `Map.groupBy()`).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17e92dd3786527b8)
