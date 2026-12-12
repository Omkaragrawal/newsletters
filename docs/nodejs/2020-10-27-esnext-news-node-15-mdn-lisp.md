---
title: "ES.next News: Node.js 15.0.0; MDN Web Docs; JS-based Lisp"
source: "ES.next News"
date: 2020-10-27
topic: nodejs
tags: [esnext-news, nodejs-releases, v8, npm, mdn]
link: ""
gmail_thread: "1756a69d539b5f4e"
---

## Summary

Node.js 15.0.0 arrives with AbortController, npm 7, throwing on unhandled rejections, experimental QUIC and V8 8.6. The issue also links Mozilla's plan for MDN Web Docs' editorial strategy and community participation, and Eslisp, a Lisp syntax and macro system for JavaScript.

## Key takeaways

- Node.js 15 throws on unhandled promise rejections by default, so a forgotten `.catch()` now crashes the process.
- Node.js 15 adds AbortController, bundles npm 7 and includes experimental QUIC support.
- V8 8.6 in Node 15 brings `Promise.any()`, `AggregateError`, `String.prototype.replaceAll()` and the logical assignment operators `&&=`, `||=` and `??=`.
- MDN Web Docs described a new editorial strategy and how the community can take part.
- Eslisp offers Lisp syntax and macros that compile to JavaScript.

## Links

- [Node.js 15.0.0: AbortController, npm 7, throw on unhandled rejections, QUIC, V8 8.6](https://medium.com/@nodejs/node-js-v15-0-0-is-here-deb00750f278) — The Node.js team's announcement of v15 and its main changes, including the V8 8.6 language features. (summary from the issue)
- [MDN Web Docs: Editorial strategy and community participation](https://hacks.mozilla.org/2020/10/mdn-web-docs-editorial-strategy-and-community-participation/) — Mozilla Hacks post on MDN's editorial direction and how contributors can help. (summary from the issue)
- [Eslisp: Lisp syntax and macro system for JavaScript](https://github.com/anko/eslisp) — The repo for a Lisp-style language with macros that compiles to JavaScript. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.0.0 adds AbortController, npm 7, throw-on-unhandled-rejection, experimental QUIC and V8 8.6. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; 8.6 adds Promise.any, AggregateError, replaceAll and logical assignment. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 is bundled with Node.js 15. · area: build-tooling
- [eslisp](https://github.com/anko/eslisp) — Lisp syntax and macro system that compiles to JavaScript. · area: build-tooling

## Worth learning next

- Audit services for unhandled promise rejections before moving to Node 15 or later.
- Use AbortController to cancel timers, fetches and streams in Node.js.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1756a69d539b5f4e)
