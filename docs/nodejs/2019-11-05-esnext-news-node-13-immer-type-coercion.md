---
title: "ES.next News: Node.js 13; Immer 5.0.0; type coercion; JS bundlers; creating specifications"
source: "ES.next News"
date: 2019-11-05
topic: nodejs
tags: [esnext-news, javascript, nodejs-releases, bundlers, immer]
link: ""
gmail_thread: "16e3bf49eca9b2fb"
---

## Summary

A short issue led by IBM's look at what Node.js 13 brings and why teams should move to Node.js 12 now. It also covers Immer 5.0.0 with Map and Set support, an explainer of how the spec handles type coercion, a comparison of JavaScript bundlers and W3C's ReSpec tool for writing specifications.

## Key takeaways

- Node.js 13 is the new odd-numbered Current line; the advice is to plan production upgrades onto Node.js 12, the even line headed for LTS.
- Immer 5.0.0 handles Maps and Sets the same way it handles plain objects, so producers can update them immutably.
- With Immer's freezing turned on, calling destructive methods such as `.set()` or `.delete()` on a frozen Map or Set throws an exception.
- The ECMAScript spec defines type coercion through a set of internal algorithms; reading them rewritten as JavaScript is a practical way to understand surprising conversions.
- ReSpec is the W3C tool used to author technical documents and web standards.

## Links

- [What's new in Node.js 13 and why you should move to Node.js 12](https://developer.ibm.com/blogs/nodejs-13-is-out-heres-what-it-means-for-you/) — An IBM developer blog post on the Node.js 13 release and the case for moving to Node.js 12. (summary from the issue)
- [Immer 5.0.0](https://github.com/immerjs/immer/releases/tag/v5.0.0) — Release notes for Immer 5, which adds Map and Set support and optional freezing that makes destructive calls throw. (summary from the issue)
- [Type coercion in JavaScript](https://2ality.com/2019/10/type-coercion.html) — Axel Rauschmayer walks through a selection of the spec's coercion algorithms, translated to JavaScript, to show how values get converted. (summary from the issue)
- [JavaScript bundlers – a comparison](https://medium.com/@ajmeyghani/javascript-bundlers-a-comparison-e63f01f2a364) — A Medium post comparing popular JavaScript bundlers side by side. (summary from the issue)
- [ReSpec](https://github.com/w3c/respec) — The W3C repository for ReSpec, a tool for creating technical documents and web standards. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; version 13 is the new Current release, with Node.js 12 recommended for production. · area: runtime
- [immer](https://github.com/immerjs/immer) — Immutable state updates through mutable-style drafts; 5.0.0 adds Map and Set support and optional freezing. · area: utilities
- [respec](https://github.com/w3c/respec) — W3C tool for writing technical documents and web specifications. · area: utilities

## Worth learning next

- Plan the move of Node.js services to the current even-numbered LTS line and track the release schedule.
- Read how the spec's ToPrimitive and ToNumber steps work to debug coercion bugs in backend validation code.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16e3bf49eca9b2fb)
