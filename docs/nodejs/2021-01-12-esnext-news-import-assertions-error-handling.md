---
title: "ES.next News: Import assertions; error handling in JS; V8 RegExp engine"
source: "ES.next News"
date: 2021-01-12
topic: nodejs
tags: [esnext-news, javascript, tc39-proposals, error-handling, v8, regex]
link: ""
gmail_thread: "176f6f3667db0211"
---

## Summary

A short issue with three articles: Axel Rauschmayer's explainer of the import assertions proposal, a broad guide to error handling in JavaScript, and V8's announcement of an extra RegExp engine that does not backtrack.

## Key takeaways

- Import assertions are a TC39 proposal that lets an `import` statement say what kind of module it expects (for example JSON), so non-JS modules can be loaded safely.
- Error handling in JavaScript covers throwing and catching `Error` objects, error types, and handling failures in promises and async functions; a single guide collects the patterns.
- V8 added a second RegExp engine that never backtracks, aimed at avoiding catastrophic backtracking (ReDoS) on hostile input.
- The non-backtracking engine was contributed by an outside developer and announced on the V8 blog.

## Links

- [ECMAScript proposal: Import assertions](https://2ality.com/2021/01/import-assertions.html) — Axel Rauschmayer's 2ality post on the proposal that lets imports declare the expected module type, such as JSON. (summary from the issue)
- [A mostly complete guide to error handling in JavaScript](https://www.valentinog.com/blog/error/) — Valentino Gagliardi's guide to errors in JavaScript, from throwing and catching to errors in async code. (summary from the issue)
- [An additional non-backtracking RegExp engine](https://v8.dev/blog/non-backtracking-regexp) — V8 blog post introducing an alternative regex engine that runs without backtracking. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — Google's JavaScript engine; gains an optional non-backtracking RegExp engine. · area: runtime

## Worth learning next

- How ReDoS attacks work and how to spot vulnerable regular expressions in Node services.
- The later evolution of import assertions into import attributes (`with { type: "json" }`).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/176f6f3667db0211)
