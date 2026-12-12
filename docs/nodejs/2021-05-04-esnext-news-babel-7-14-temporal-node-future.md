---
title: "ES.next News: Babel 7.14.0; Temporal API; future of Node.js; optimizing JS via compilation; cloning objects; parseInt() puzzle"
source: "ES.next News"
date: 2021-05-04
topic: nodejs
tags: [esnext-news, javascript, babel, temporal, nodejs, compilers]
link: ""
gmail_thread: "1793784c69fac891"
---

## Summary

Babel 7.14.0 enables the new class features by default, supports TypeScript 4.3 and improves CommonJS interop. The issue also covers a two-minute tour of the Temporal date API, a talk on the future of Node.js, an optimizing compiler that turns JavaScript into C++ and back, cloning objects with graph theory and a `parseInt()` puzzle.

## Key takeaways

- Babel 7.14.0 turns on class fields and private methods by default in `@babel/preset-env`, adds TypeScript 4.3 syntax support and improves interop when ES modules import CommonJS.
- Temporal is the proposed replacement for `Date`, with separate immutable types for plain dates, times, instants and zoned date-times.
- Node.js leaders discussed where the project is heading in a 28-minute video.
- Deep-cloning objects with cycles and shared references is a graph problem: track visited nodes so each object is copied once.
- `parseInt(0.0000005)` returns `5` because the number is first turned into the string `"5e-7"`; use `Math.floor()` or `Math.trunc()` to round numbers.

## Links

- [Babel 7.14.0: new class features enabled by default, TypeScript 4.3, and better CommonJS interop](https://babeljs.io/blog/2021/04/29/7.14.0) — Babel's release post for 7.14.0. (summary from the issue)
- [ECMAScript Temporal API in 2 minutes](https://bkardell.com/blog/TemporalIn2Min.html) — Brian Kardell's quick overview of the Temporal date and time API. (summary from the issue)
- [What's next: the future of Node.js](https://www.youtube.com/watch?v=vrnToZP47Ro) — A 28-minute video with Node.js project members on the platform's future. (summary from the issue)
- [An optimizing compiler: JavaScript to C++ to faster JavaScript](https://medium.com/leaningtech/a-javascript-optimizing-compiler-3fd3f49bd071) — Leaning Technologies describes speeding up JavaScript by compiling it through C++. (summary from the issue)
- [Cloning JavaScript objects with graph theory](https://andreasimonecosta.dev/posts/cloning-javascript-objects-with-graph-theory/) — Andrea Simone Costa treats deep cloning as a graph traversal problem. (summary from the issue)
- [Solving a mystery behavior of parseInt()](https://dmitripavlutin.com/parseint-mystery-javascript/) — Dmitri Pavlutin explains a surprising `parseInt()` result. (summary from the issue)

## Packages and tools

- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.14.0 enables new class features by default and adds TypeScript 4.3 support. · area: build-tooling
- [@babel/preset-env](https://www.npmjs.com/package/@babel/preset-env) — Babel preset that now includes class fields and private methods by default. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime whose future direction is discussed in the talk. · area: runtime

## Worth learning next

- `structuredClone()` in Node 17+ as the built-in deep clone that handles cycles.
- The Temporal polyfill and how it compares with date-fns or Luxon in Node services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1793784c69fac891)
