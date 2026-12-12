---
title: "ES.next News: Grunt 1.1.0; pointer compression in V8; AST, uses, tooling"
source: "ES.next News"
date: 2020-03-31
topic: nodejs
tags: [esnext-news, v8, memory, build-tooling, ast]
link: ""
gmail_thread: "1713108110b2b4de"
---

## Summary

A short issue: Grunt 1.1.0 ships with internal updates, the V8 team explains how pointer compression cuts heap memory, and the TalkScript podcast discusses abstract syntax trees and the tools built on them.

## Key takeaways

- Grunt 1.1.0 is mainly an internal maintenance release of the task runner.
- V8's pointer compression stores heap pointers in 32 bits instead of 64 on 64-bit systems, reducing memory use of the JavaScript heap.
- ASTs are the shared structure behind linters, formatters, compilers and codemods, which is why understanding them pays off across tooling.

## Links

- [Grunt 1.1.0 released](https://gruntjs.com/blog/2020-03-16-grunt-1.1.0-released) — Announcement of Grunt 1.1.0, a release focused on internal updates. (summary from the issue)
- [Pointer compression in V8](https://v8.dev/blog/pointer-compression) — The V8 team explains how compressing pointers shrinks heap memory. (summary from the issue)
- [TalkScript podcast: AST, uses, and tooling](https://www.sitepen.com/talkscript-podcast/episode-55-asts-uses-and-tooling/) — A 39-minute SitePen episode on abstract syntax trees and what tools do with them. (summary from the issue)

## Packages and tools

- [grunt](https://gruntjs.com/) — JavaScript task runner; 1.1.0 contains internal updates. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript engine that now uses pointer compression to save heap memory. · area: runtime

## Worth learning next

- How pointer compression affects Node.js heap limits and memory use.
- Writing a simple AST transform with Babel or a similar parser.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1713108110b2b4de)
