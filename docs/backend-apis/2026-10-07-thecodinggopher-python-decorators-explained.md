---
title: "Python Decorators Explained"
source: "The Coding Gopher"
date: 2026-10-07
topic: backend-apis
tags: [python, design-patterns, clean-code, cross-cutting-concerns]
link: "https://thecodinggopher.substack.com/p/what-are-decorators"
gmail_thread: "1a11307e986ad616"
---

## Summary

A walkthrough of decorators as higher-order functions that wrap a function to add behaviour (timing, auth, caching, retries, transactions) without touching its body. It builds a timing decorator in Python, then covers decorator factories that take arguments and stacking order, and frames decorators as a way to keep cross-cutting concerns out of business logic.

## Key takeaways

- A decorator takes a function, returns a wrapper that runs extra logic around the original call, and works because functions are first-class values.
- Forward `*args, **kwargs` so the decorator fits any signature, and always use `functools.wraps` so the wrapped function keeps its name and docstring for debuggers and docs.
- A decorator with options is a factory: an outer function takes the options and returns the real decorator (e.g. `@require_permission(role="admin")`).
- Stacked decorators apply bottom-up: the one closest to the function wraps it first.
- Typical production uses: login checks, memoisation (`functools.lru_cache`), retry loops for transient errors, and opening/committing DB transactions.

## Links

- [Python Decorators Explained](https://thecodinggopher.substack.com/p/what-are-decorators) — The post itself; its only other links are a sponsor slot.

## Packages and tools

- [functools](https://docs.python.org/3/library/functools.html) — Python standard module providing `wraps` and `lru_cache`, both used in the examples. · area: utilities

## Worth learning next

- The same pattern in Node.js: higher-order middleware in Express/Fastify and TypeScript's standard decorators.
- Retry and transaction wrappers as reusable middleware in a Node.js service.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/what-are-decorators
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11307e986ad616)
