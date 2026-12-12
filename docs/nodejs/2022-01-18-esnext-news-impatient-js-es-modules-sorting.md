---
title: "ES.next News: Book “Impatient JS ES2022”; book “Understanding JS Promises”; ES modules via packages; sorting arrays"
source: "ES.next News"
date: 2022-01-18
topic: nodejs
tags: [esnext-news, javascript, ecmascript-2022, esm, promises]
link: ""
gmail_thread: "17e6d8ada43db3dc"
---

## Summary

A short, reading-heavy issue: the ES2022 edition of Axel Rauschmayer's free online book "JavaScript for impatient programmers" and Nicholas Zakas's free ebook on promises. It also links a 2ality overview of how ECMAScript modules are published and consumed through npm packages, and a post on sorting arrays in JavaScript.

## Key takeaways

- "JavaScript for impatient programmers" now covers ECMAScript 2022 and can be read free online at exploringjs.com.
- "Understanding JavaScript Promises" by Nicholas C. Zakas is offered as a free ebook.
- Publishing ESM through packages involves several kinds of module specifiers (relative, bare, absolute) and package.json fields such as `exports`; the 2ality post maps out the whole picture.
- `Array.prototype.sort()` sorts in place and compares values as strings by default, so numeric sorting needs a compare function.

## Links

- [JavaScript for impatient programmers (ES2022 edition)](https://exploringjs.com/impatient-js/) — Axel Rauschmayer's book on modern JavaScript, updated for ECMAScript 2022 and free to read online. (summary from the issue)
- [Understanding JavaScript Promises](https://ebooks.humanwhocodes.com/promises) — A free ebook by Nicholas C. Zakas explaining how promises work, from basics to chaining and async functions. (summary from the issue)
- [Publishing and consuming ECMAScript modules via packages – the big picture](https://2ality.com/2022/01/esm-specifiers.html) — A 2ality overview of how ES modules are shipped in npm packages and resolved by Node.js, browsers and bundlers, covering specifier types and package.json settings. (summary from the issue)
- [Sorting arrays in JavaScript](https://blog.fildon.me/sorting-in-javascript) — A blog post on how JavaScript's array sorting behaves and how to write compare functions. (summary from the issue)

## Worth learning next

- Read the Node.js docs on the package.json `exports` and `imports` fields to ship dual ESM/CommonJS packages correctly.
- Review how promise chaining and error handling interact with async/await.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17e6d8ada43db3dc)
