---
title: "ES.next News: ES2020; Babel – records and tuples; understanding ES spec; WebAssembly without Emscripten; event sourcing"
source: "ES.next News"
date: 2020-04-06
topic: nodejs
tags: [esnext-news, es2020, tc39-proposals, webassembly, event-sourcing]
link: ""
gmail_thread: "1715017795717b6b"
---

## Summary

The issue sums up the final ECMAScript 2020 feature set and points to Bloomberg's Babel transform and polyfill for the Record and Tuple proposal. It also has part 3 of V8's guide to the ECMAScript spec (syntax), a guide to building WebAssembly from C/C++ without Emscripten, and an overview of event sourcing as an architecture pattern.

## Key takeaways

- ECMAScript 2020's feature set is final; Axel Rauschmayer's post lists what made it in.
- Records and Tuples are proposed deeply immutable, compared-by-value versions of objects and arrays; Bloomberg's Babel plugin and polyfill let you try them early.
- Part 3 of V8's spec guide covers how the ECMAScript grammar and syntax sections are written.
- C and C++ can be compiled to WebAssembly with plain clang tooling, without the larger Emscripten toolchain.
- Event sourcing stores every state change as an event and rebuilds current state from the log, which helps auditing and replay.

## Links

- [ECMAScript 2020: the final feature set](https://2ality.com/2019/12/ecmascript-2020.html) — Axel Rauschmayer lists the features included in ES2020. (summary from the issue)
- [Record and Tuple polyfill and Babel transform](https://github.com/bloomberg/record-tuple-polyfill) — Bloomberg's repo with a Babel transform and polyfill for the Record and Tuple proposal. (summary from the issue)
- [Understanding the ECMAScript spec, part 3: syntax](https://v8.dev/blog/understanding-ecmascript-part-3) — Part 3 of V8's series on reading the spec, focused on its syntax and grammar. (summary from the issue)
- [WebAssembly without Emscripten](http://schellcode.github.io/webassembly-without-emscripten) — A guide to compiling C/C++ to WebAssembly without Emscripten. (summary from the issue)
- [Event sourcing, an architectural pattern](https://www.sitepen.com/blog/architecture-spotlight-event-sourcing/) — A SitePen article introducing event sourcing. (summary from the issue)

## Packages and tools

- [record-tuple-polyfill](https://github.com/bloomberg/record-tuple-polyfill) — Babel transform and polyfill for the Record and Tuple proposal. · area: build-tooling

## Worth learning next

- Event sourcing and CQRS for financial ledgers and audit trails.
- Value semantics in JavaScript: what Records and Tuples would change for equality checks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1715017795717b6b)
