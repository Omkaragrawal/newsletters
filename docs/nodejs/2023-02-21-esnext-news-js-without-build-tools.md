---
title: "ES.next News: JS without build tools; single-executable applications via Node.js; RegExps and streamed text; Well-known symbols"
source: "ES.next News"
date: 2023-02-21
topic: nodejs
tags: [esnext-news, javascript, single-executable-apps, regex, build-tools]
link: ""
gmail_thread: "186745474e65d86a"
---

## Summary

Julia Evans makes the case for small JavaScript projects without a build system, and Node.js merges a first, deliberately minimal version of single-executable applications. The issue also covers the difficulty of running regular expressions over streamed text and an explainer on well-known symbols.

## Key takeaways

- Node's first single-executable support takes one JavaScript file and produces one executable that runs it; bundle your code first, as multi-module virtual file systems are only planned.
- Many frontend libraries assume a build step, which makes simple build-free projects hard; Julia Evans explains why she still usually avoids one.
- JavaScript regular expressions can't easily match text that arrives in chunks, which matters for streams in Node.
- Well-known symbols such as `Symbol.iterator` and `Symbol.hasInstance` are unregistered symbols that are the same across realms and act as protocol hooks.

## Links

- [Writing JavaScript without a build system](https://jvns.ca/blog/2023/02/16/writing-javascript-without-a-build-system/) — Julia Evans on what build systems offer, why she usually skips them for small projects, and the friction when libraries require one. (summary from the issue)
- [Merged into Node.js: support for single-executable applications](https://github.com/nodejs/node/pull/45038) — The Node.js PR adding a minimal single-executable feature: one JS file in, one executable out. (summary from the issue)
- [Single-executable team meeting notes, 2022-10-01](https://github.com/nodejs/single-executable/blob/c7008ecd67a395c7c902d602f2f116e2c5744bc9/meetings/2022-10-01.md) — Meeting notes from the Node single-executable effort, cited for the plan to add an internal virtual file system later. (summary from the issue)
- [Let's make JavaScript RegExps streamy](https://socket.dev/blog/let-s-make-js-regexps-streamy) — Bradley Meck describes the problem of matching regular expressions against text that arrives in chunks. (summary from the issue)
- [Well-known symbols in JavaScript](https://h3manth.com/posts/Well-known-symbols/) — Hemanth explains well-known symbols and how they customise language behaviour. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; merged a minimal single-executable applications feature. · area: runtime

## Worth learning next

- Package a small Node CLI as a single executable after bundling it with esbuild.
- Patterns for parsing streamed text in Node without buffering everything.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/186745474e65d86a)
