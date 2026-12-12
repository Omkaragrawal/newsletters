---
title: "ES.next News: Prettier 2.7; Deno 1.23; web streams; block statements; statically transform module specifiers"
source: "ES.next News"
date: 2022-06-21
topic: nodejs
tags: [esnext-news, prettier, deno, web-streams, esm]
link: ""
gmail_thread: "1818667664e38fd6"
---

## Summary

Prettier 2.7 adds a `--cache` option and TypeScript 4.7 syntax, and Deno 1.23 stops type-checking by default in `deno run`, `deno eval` and `deno cache`. The issue also has a tutorial on web streams in Node.js, a short note on nested block statements, and Zach Leatherman's esm-import-transformer for rewriting module specifiers.

## Key takeaways

- Prettier 2.7's `--cache` flag formats only files whose cache keys changed, which can make CLI runs much faster; it also formats TypeScript 4.7 syntax.
- Deno 1.23 no longer type-checks by default in `deno run`, `deno eval` and `deno cache`.
- Deno 1.23 also watches dynamic imports, updates `deno task` and `deno fmt`, supports SIGINT/SIGBREAK on Windows, adds `deflate-raw` to Compression/DecompressionStream and moves to TypeScript 4.7.
- Web streams are a cross-platform standard for browsers, Node.js and Deno; for example, the Response from `fetch()` exposes a web stream as `.body`.
- Nested block statements `{ ... }` let you reuse `const` names, handy in tests and consoles.
- esm-import-transformer searches and replaces module specifiers in source code, for example turning a bare `lit` import into a CDN URL so Node-style code runs in browsers.

## Links

- [Prettier 2.7: new --cache CLI option and TypeScript 4.7 syntax](https://prettier.io/blog/2022/06/14/2.7.0.html) — Prettier's release post introducing the cache option and TS 4.7 formatting. (summary from the issue)
- [Deno 1.23](https://deno.com/blog/v1.23) — Release post for Deno 1.23, which drops default type checking in run, eval and cache and brings many smaller updates. (summary from the issue)
- [Using web streams on Node.js](https://2ality.com/2022/06/web-streams-nodejs.html) — A 2ality tutorial with many examples of web streams in Node.js that mostly apply to other platforms too. (summary from the issue)
- [The JavaScript block statement](https://www.webpro.nl/scraps/javascript-block-statement) — A short note on using nested blocks to reuse variable names. (summary from the issue)
- [Use esm-import-transformer for "isomorphic-ish" ECMAScript modules](https://www.zachleat.com/web/esm-import-transformer/) — Zach Leatherman introduces a utility that rewrites import specifiers so the same module source works in Node.js and browsers. (summary from the issue)

## Packages and tools

- [prettier](https://www.npmjs.com/package/prettier) — Code formatter; 2.7 adds `--cache` and TypeScript 4.7 syntax. · area: build-tooling
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.23 stops type-checking by default in run, eval and cache. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript compiler; 4.7 syntax is now supported by Prettier and Deno. · area: build-tooling
- [esm-import-transformer](https://www.npmjs.com/package/esm-import-transformer) — Rewrites ES module import specifiers in source code. · area: build-tooling
- [lit](https://www.npmjs.com/package/lit) — Web components library used as the example for rewriting imports to a CDN. · area: frontend-ui

## Worth learning next

- Convert a Node.js stream pipeline to web streams and compare the APIs (`Readable.toWeb()` / `fromWeb()`).
- Add `prettier --cache` to pre-commit hooks and CI to speed up formatting checks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1818667664e38fd6)
