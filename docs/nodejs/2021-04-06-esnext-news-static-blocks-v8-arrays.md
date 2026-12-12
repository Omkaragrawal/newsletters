---
title: "ES.next News: Class static initializer blocks; arrays in V8; Math.random() in V8"
source: "ES.next News"
date: 2021-04-06
topic: nodejs
tags: [esnext-news, javascript, v8, classes, engine-internals]
link: ""
gmail_thread: "178a752bdbed029a"
---

## Summary

A V8-focused issue: the V8 feature explainer for class static initializer blocks, and two deep dives by Andrey Pechkurov on how V8 stores arrays internally and how it implements `Math.random()`.

## Key takeaways

- Class static blocks (`static { ... }` inside a class body) run once when the class is defined and can access the class's private fields, which helps with complex static setup.
- V8 tracks an "elements kind" for each array (small integers, doubles or generic values, packed or holey) and picks faster code paths for the more specific kinds.
- Creating holes or mixing value types can move an array to a slower kind permanently, so keep arrays dense and uniform in hot code.
- V8's `Math.random()` uses the xorshift128+ algorithm; it is not cryptographically secure, so use `crypto.getRandomValues()` or Node's `crypto` module for tokens and secrets.

## Links

- [Class static initializer blocks](https://v8.dev/features/class-static-initializer-blocks) — V8's explainer of the class static block feature. (summary from the issue)
- [V8 deep dives: understanding array internals](https://itnext.io/v8-deep-dives-understanding-array-internals-5b17d7a28ecc) — Andrey Pechkurov explains how V8 represents arrays in memory. (summary from the issue)
- [V8 deep dives: random thoughts on Math.random()](https://apechkurov.medium.com/v8-deep-dives-random-thoughts-on-math-random-fb155075e9e5) — Andrey Pechkurov looks at how V8 generates random numbers. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; adds class static initializer blocks. · area: runtime

## Worth learning next

- Node's `crypto.randomUUID()` and `crypto.randomInt()` for secure random values.
- Hidden classes and inline caches in V8, and how object shapes affect performance.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178a752bdbed029a)
