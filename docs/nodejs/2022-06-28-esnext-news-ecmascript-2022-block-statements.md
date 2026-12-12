---
title: "ES.next News: ECMAScript 2022; block statements; void 0"
source: "ES.next News"
date: 2022-06-28
topic: nodejs
tags: [esnext-news, ecmascript-2022, javascript, classes, top-level-await]
link: ""
gmail_thread: "181aa73df7893413"
---

## Summary

Ecma International has approved ECMAScript 2022, and 2ality lists what is new: class fields, private members and static blocks, top-level await, `error.cause`, `.at()`, RegExp match indices and `Object.hasOwn()`. Kyle Simpson defends block statements for local scopes, and a post explains why `void 0` is no longer needed. The editors also announce a summer break until September 13.

## Key takeaways

- ES2022 classes get public instance and static fields, private fields, private methods and accessors (static and non-static), and static initialization blocks.
- `#priv in obj` checks whether an object has a given private slot.
- Top-level `await` is now standard in modules, and errors can carry a `cause`.
- `.at()` works on strings, arrays and typed arrays; RegExp match indices (the `d` flag) and `Object.hasOwn(obj, key)` are also in ES2022.
- `void 0` was used instead of `undefined` because `undefined` could be overwritten before ES5/ES6; that is no longer a concern, so plain `undefined` is fine.
- The newsletter paused for July and August, returning on September 13.

## Links

- [Ecma International approves ECMAScript 2022: What's new?](https://2ality.com/2022/06/ecmascript-2022.html) — A 2ality list of every feature in ECMAScript 2022 with explanations. (summary from the issue)
- [In defense of blocks for local scopes](https://gist.github.com/getify/712d994419326b53cabe20138161908b) — Kyle Simpson argues for using block statements to give a group of statements its own scope. (summary from the issue)
- [You don't need void 0 in JavaScript](https://p42.ai/blog/2022-05-10/you-dont-need-void-0) — Explains why `void 0` stood in for `undefined` in older code and why that is no longer necessary. (summary from the issue)

## Worth learning next

- Use private class fields and static blocks in Node.js service classes instead of underscore-prefixed properties.
- Use `error.cause` when wrapping errors so logs keep the original failure.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181aa73df7893413)
