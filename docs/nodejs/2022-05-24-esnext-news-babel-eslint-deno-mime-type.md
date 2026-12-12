---
title: "ES.next News: Babel 7.18.0; ESLint v8.16.0; Deno 1.22; JavaScript MIME type; property paths"
source: "ES.next News"
date: 2022-05-24
topic: nodejs
tags: [esnext-news, babel, eslint, deno, typescript]
link: ""
gmail_thread: "180f635415722121"
---

## Summary

Babel 7.18.0 adds destructuring of private class elements and TypeScript 4.7 features, ESLint 8.16.0 gives editor suggestions for one rule, and Deno 1.22 changes its type-checking defaults ahead of 1.23. The issue also explains RFC 9239, which makes `text/javascript` the only standard JavaScript MIME type, and introduces the Wild Wild Path library for accessing properties by key paths.

## Key takeaways

- Babel 7.18.0 supports private destructuring such as `const { #x: x, y } = this;` and TypeScript 4.7's instantiation expressions, variance annotations and `infer` constraints.
- ESLint 8.16.0's `no-misleading-character-class` rule now offers editor suggestions for some of its reports.
- Deno 1.22 updates default type checking (preparing for `deno run` not type-checking in 1.23), removes unstable `Deno.emit()`, `Deno.formatDiagnostics()` and `Deno.applySourceMap()`, and makes the Deno namespace available in workers.
- Deno 1.22 also adds a `--no-config` flag and `navigator.userAgent`.
- RFC 9239 makes `text/javascript` the only standard JavaScript MIME type; in practice nothing changes, and `.js` works fine for modules, so `.mjs` is not required.
- Wild Wild Path gets, sets and lists properties using dot paths, wildcards (`foo.*`, `**.bar`), regexps, slices (`foo.0:2`) and unions.

## Links

- [Babel 7.18.0 released](https://babeljs.io/blog/2022/05/19/7.18.0.html) — Babel release post adding private destructuring and support for new TypeScript 4.7 features. (summary from the issue)
- [ESLint v8.16.0 released](https://eslint.org/blog/2022/05/eslint-v8.16.0-released) — ESLint release post; `no-misleading-character-class` now provides suggestions. (summary from the issue)
- [Deno 1.22](https://deno.com/blog/v1.22) — Release notes for Deno 1.22 with new type-checking defaults, removed unstable APIs, Deno namespace in workers, `--no-config` and `navigator.userAgent`. (summary from the issue)
- [RFC 9239: Updates to ECMAScript media types](https://2ality.com/2022/05/rfc-9239.html) — A 2ality post on what the new RFC means for JavaScript MIME types and the `.mjs` extension. (summary from the issue)
- [Wild Wild Path](https://github.com/ehmicky/wild-wild-path) — Repo for a library that reads and writes object properties via flexible key paths. (summary from the issue)

## Packages and tools

- [Babel](https://babeljs.io/) — JavaScript compiler; 7.18.0 adds private destructuring and TypeScript 4.7 features. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 8.16.0 adds suggestions to no-misleading-character-class. · area: build-tooling
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.22 changes type-checking defaults and removes unstable emit APIs. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript compiler; 4.7 features are now supported by Babel. · area: build-tooling
- [wild-wild-path](https://github.com/ehmicky/wild-wild-path) — Get, set and list object properties via paths with wildcards, regexps, slices and unions. · area: utilities

## Worth learning next

- Check that servers and CDNs send `text/javascript` for JS and module files.
- Learn TypeScript 4.7's ESM support for Node.js (`module: node16`) when migrating backends to ESM.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180f635415722121)
