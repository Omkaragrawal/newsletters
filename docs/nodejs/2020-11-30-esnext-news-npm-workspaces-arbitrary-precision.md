---
title: "ES.next News: Npm workspaces; arbitrary-precision math"
source: "ES.next News"
date: 2020-11-30
topic: nodejs
tags: [esnext-news, npm, workspaces, monorepo, arbitrary-precision]
link: ""
gmail_thread: "1761981fc6e87e2c"
---

## Summary

The last issue of 2020 before a December break (back on 12 January 2021). It explains what you need to know about npm 7 workspaces and walks through writing your own arbitrary-precision math library in JavaScript.

## Key takeaways

- npm 7 workspaces let one repository manage several packages, linking them together and installing their dependencies from the root.
- JavaScript numbers are floating point, which is why results like `0.1 + 0.2` are off; an arbitrary-precision library avoids that.
- Building a small arbitrary-precision library is a good way to understand how such libraries represent and add numbers.
- The newsletter paused for December 2020 and resumed on 12 January 2021.

## Links

- [What you need to know about npm workspaces](https://hyperfoo.io/posts/npm-7-workspaces-1) — An introduction to npm 7 workspaces and how to set up a multi-package repository with them. (summary from the issue)
- [Sick of the stupid jokes? Write your own arbitrary-precision JavaScript math library](https://jrsinclair.com/articles/2020/sick-of-the-jokes-write-your-own-arbitrary-precision-javascript-math-library/) — A tutorial on writing a JavaScript library for exact arithmetic instead of relying on floating point. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 workspaces manage several packages in one repository. · area: build-tooling

## Worth learning next

- Convert a small multi-package project to npm workspaces and compare with pnpm workspaces.
- Use BigInt or a decimal library for money calculations in Node.js services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1761981fc6e87e2c)
