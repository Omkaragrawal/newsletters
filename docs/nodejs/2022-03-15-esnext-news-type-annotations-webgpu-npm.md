---
title: "ES.next News: Type annotations; WebGPU; npm package `-`; console-based debugging; name clashes with proposed features"
source: "ES.next News"
date: 2022-03-15
topic: nodejs
tags: [esnext-news, typescript, ecmascript-proposals, webgpu, debugging]
link: ""
gmail_thread: "17f8def12e244eb5"
---

## Summary

The main story is a proposal to add type annotation syntax to JavaScript that engines would ignore at runtime and type checkers would use at development time. The issue also covers WebGPU, an empty npm package named `-` with over 700,000 downloads, console debugging beyond `console.log()`, and how name clashes with existing code force proposed features to be renamed.

## Key takeaways

- The type-annotations proposal would let JavaScript carry type syntax that engines skip, so TypeScript-like code could run without a compile step; the cost is a more complex JavaScript grammar.
- Axel Rauschmayer's 2ality post collects reactions from several people on what the proposal would mean for the JS and TS ecosystems.
- WebGPU is an upcoming web API that gives JavaScript low-level, general-purpose access to GPUs, including compute work.
- A single hyphen is a valid npm package name; the empty `-` package got over 700,000 downloads, most likely from typos in `npm install` commands.
- `console.table()`, `console.group()` and `console.assert()` give more structured debugging output than plain `console.log()`.
- When a proposed method or global clashes with existing code on the web, TC39 renames it; the 2ality post lists features that were renamed for this reason.

## Links

- [A proposal for type syntax in JavaScript](https://devblogs.microsoft.com/typescript/a-proposal-for-type-syntax-in-javascript/) — The TypeScript team describes a proposal for type annotations in JavaScript that runtimes ignore and static checkers use. (summary from the issue)
- [Axel's blog post on type annotations](https://2ality.com/2022/03/type-annotations-first-look.html) — Axel's 2ality post gathering various people's thoughts on the type-annotations proposal. (summary from the issue)
- [WebGPU – all of the cores, none of the canvas](https://surma.dev/things/webgpu/) — Surma introduces WebGPU and its use for general-purpose GPU computing from JavaScript. (summary from the issue)
- [Empty npm package '-' has over 700,000 downloads – here's why](https://www.bleepingcomputer.com/news/software/empty-npm-package-has-over-700-000-downloads-heres-why/) — BleepingComputer reports on the do-nothing `-` package and why typos keep installing it. (summary from the issue)
- [Console-based debugging in JavaScript: beyond console.log()](https://suze.dev/blog/debugging-javascript-beyond-console-log/) — A guide to `console.table()`, `console.group()` and `console.assert()`. (summary from the issue)
- [JavaScript naming conflicts: How existing code can force proposed features to be renamed](https://2ality.com/2022/03/naming-conflicts.html) — A 2ality post on how web-compatibility clashes rename proposed features, with a list of past renames. (summary from the issue)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript whose team co-authored the type-annotations proposal. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager whose registry accepts `-` as a package name. · area: build-tooling

## Worth learning next

- Use JSDoc type comments with `tsc --checkJs` to type-check plain JavaScript today.
- Learn the Node.js inspector and console APIs for structured debugging of backend code.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f8def12e244eb5)
