---
title: "ES.next News: ECMAScript 2023; analyze V8 performance; Rome v12.1.0"
source: "ES.next News"
date: 2023-05-16
topic: nodejs
tags: [esnext-news, tc39, v8, performance, linting]
link: ""
gmail_thread: "18824b39f8215c4a"
---

## Summary

The New Stack lists what is new in ECMAScript 2023 and what comes after it, and Microsoft's TypeScript team releases Deopt Explorer, a VS Code extension for digging into V8 deoptimizations. Rome 12.1 adds stage 3 decorators, git-aware ignores and a migrate command.

## Key takeaways

- ES2023 adds change Array by copy, `findLast()`/`findLastIndex()`, symbols as WeakMap keys and hashbang (`#!`) grammar in JavaScript itself.
- Deopt Explorer reads V8 trace logs and shows deoptimizations, inline caches and object types; the TypeScript team used it to find real compiler speedups that CPU profiles and heap snapshots missed.
- Rome 12.1.0 supports stage 3 decorators, reads `.gitignore` via its first VCS (git) integration, adds lint rules, a `rome migrate` command for config changes and a help command.

## Links

- [The new JavaScript features coming in ECMAScript 2023](https://thenewstack.io/the-new-javascript-features-coming-in-ecmascript-2023/) — Mary Branscombe covers the ES2023 additions and the larger proposals in the pipeline after it. (summary from the issue)
- [Change Array by copy proposal](https://github.com/tc39/proposal-change-array-by-copy) — TC39 proposal for non-mutating array methods such as `toSorted()` and `with()`. (summary from the issue)
- [Array find from last proposal](https://github.com/tc39/proposal-array-find-from-last) — TC39 proposal adding `findLast()` and `findLastIndex()`. (summary from the issue)
- [Symbols as WeakMap keys proposal](https://github.com/tc39/proposal-symbols-as-weakmap-keys) — TC39 proposal allowing non-registered symbols as WeakMap keys. (summary from the issue)
- [Hashbang grammar proposal](https://github.com/tc39/proposal-hashbang) — TC39 proposal that lets JavaScript accept and ignore a leading `#!` line. (summary from the issue)
- [Introducing Deopt Explorer](https://devblogs.microsoft.com/typescript/introducing-deopt-explorer/) — Ron Buckton presents the VS Code extension the TypeScript team built to analyse V8 deoptimizations and inline caches. (summary from the issue)
- [Rome v12.1.0](https://rome.tools/blog/2023/05/10/rome12_1/) — Release post with stage 3 decorators, git support, new lint rules and `rome migrate`. (summary from the issue)

## Packages and tools

- [Deopt Explorer](https://devblogs.microsoft.com/typescript/introducing-deopt-explorer/) — VS Code extension that analyses V8 trace logs for deopts, inline caches and object shapes. · area: observability
- [Rome](https://rome.tools/) — Rust linter and formatter; 12.1 adds stage 3 decorators, git ignore support and rome migrate. · area: build-tooling

## Worth learning next

- Profile a hot Node.js code path with V8 trace flags and Deopt Explorer.
- Hidden classes and inline caches in V8, and how object shape changes cause deopts.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18824b39f8215c4a)
