---
title: "ES.next News: WebAssembly vs. JS; private brand checks; classes are more than syntactic sugar"
source: "ES.next News"
date: 2021-04-20
topic: nodejs
tags: [esnext-news, javascript, webassembly, performance, classes, private-fields]
link: ""
gmail_thread: "178ef6bd28a36999"
---

## Summary

Surma tests whether compiling JavaScript-like code to WebAssembly makes it faster, V8 explains private brand checks (`#foo in obj`), and Andrea Giammarchi argues that JavaScript classes are not just syntactic sugar over prototypes.

## Key takeaways

- WebAssembly is not automatically faster than JavaScript: Surma's experiments port code to AssemblyScript and find results depend heavily on the workload and on optimisation.
- Private brand checks let you write `#foo in obj` to test whether an object has a given private field, without a try/catch around the access.
- Classes behave differently from hand-written constructor functions in several ways (they must be called with `new`, can extend built-ins properly, and support private fields), so they are more than sugar.

## Links

- [Is WebAssembly magic performance pixie dust?](https://surma.dev/things/js-to-asc/) — Surma compares JavaScript with WebAssembly built from AssemblyScript to see when Wasm helps performance. (summary from the issue)
- [Private brand checks: #foo in obj](https://v8.dev/features/private-brand-checks) — V8's explainer of the `in` check for private fields. (summary from the issue)
- [JavaScript classes are not “just syntactic sugar”](https://webreflection.medium.com/js-classes-are-not-just-syntactic-sugar-28690fedf078) — Andrea Giammarchi on the behaviours classes have that plain functions don't. (summary from the issue)

## Packages and tools

- [AssemblyScript](https://www.assemblyscript.org/) — TypeScript-like language that compiles to WebAssembly, used in Surma's benchmarks. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript engine; ships private brand checks. · area: runtime

## Worth learning next

- When WebAssembly pays off in Node (native-like compute, image or crypto work) versus N-API addons.
- Private class fields and methods in TypeScript and Node.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178ef6bd28a36999)
