---
title: "ES.next News: V8 v9.0; error cause; immaturity of JS tools"
source: "ES.next News"
date: 2021-03-23
topic: nodejs
tags: [esnext-news, javascript, v8, error-handling, tooling]
link: ""
gmail_thread: "1785fb37728127e3"
---

## Summary

A short issue: V8 9.0 brings RegExp match indices, faster `super` property access and inlined JS-to-Wasm calls. Hemanth explains the error cause proposal, and Jared White argues that the JavaScript tooling ecosystem is still surprisingly immature.

## Key takeaways

- V8 9.0 ships RegExp match indices: with the `d` flag, match results get an `indices` property with the start and end of each capture group.
- `super.prop` access is now much faster in V8 9.0, and calls from JavaScript into WebAssembly can be inlined.
- The error cause proposal adds `new Error(message, { cause })`, so wrapped errors keep a reference to the original error for debugging.
- Jared White's essay criticises the churn and rough edges of JavaScript build tooling.

## Links

- [V8 release v9.0](https://v8.dev/blog/v8-release-90) — V8 release notes covering RegExp match indices, faster `super` property access and inlined JS-to-Wasm calls. (summary from the issue)
- [Error cause in JavaScript](https://dev.to/hemanth/error-cause-in-javascript-425d) — Hemanth introduces the proposal for attaching a cause to an error. (summary from the issue)
- [The shocking immaturity of JavaScript](https://dev.to/jaredcwhite/the-shocking-immaturity-of-javascript-c70) — An opinion piece on how immature JavaScript tools still are. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; 9.0 adds RegExp match indices, faster `super` access and inlined JS-to-Wasm calls. · area: runtime

## Worth learning next

- Using `{ cause }` when rethrowing errors in Node services so logs keep the root cause.
- WebAssembly interop costs between JavaScript and Wasm.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1785fb37728127e3)
