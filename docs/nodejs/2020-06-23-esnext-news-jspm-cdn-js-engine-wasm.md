---
title: "ES.next News: CDN for ES modules; Working on a JS engine; 20 years of JS; pushing limits of Wasm"
source: "ES.next News"
date: 2020-06-23
topic: nodejs
tags: [esnext-news, es-modules, cdn, javascript-engines, webassembly, javascript-history]
link: ""
gmail_thread: "172e151b065eb18f"
---

## Summary

The jspm.dev CDN launched, serving any npm package as an ES module that browsers can import by URL. The issue also links Mozilla's "Compiler Compiler" Twitch series on working inside a JavaScript engine, Brendan Eich's reflections on 20-plus years of JavaScript, and a Leaning Technologies post on pushing browsers to their limits with WebAssembly.

## Key takeaways

- jspm.dev lets a browser import an npm package directly as an ES module, for example `import * as pkg from 'https://jspm.dev/some-package'`, with no install or bundling step.
- Compiler Compiler is a Mozilla Twitch series, about an hour per episode, showing real work on a JavaScript engine.
- Brendan Eich, JavaScript's creator, gave ZDNet his view of the language's two decades.
- Leaning Technologies' first "Extreme WebAssembly" post explores how far browser engines can be pushed with large Wasm workloads.

## Links

- [The new jspm.dev module CDN has been released](https://jspm.org/jspm-dev-release) — jspm announces a CDN that serves any npm package as an ES module importable by URL. (summary from the issue)
- [Compiler Compiler: working on a JavaScript engine](https://hacks.mozilla.org/2020/06/compiler-compiler-working-on-a-javascript-engine/) — Mozilla Hacks introduces a Twitch series of hour-long episodes on engine development. (summary from the issue)
- [JavaScript creator Eich: My take on 20 years of the world’s top programming language](https://www.zdnet.com/article/javascript-creator-eich-my-take-on-20-years-of-the-worlds-top-programming-language/) — A ZDNet piece with Brendan Eich's look back at JavaScript's history. (summary from the issue)
- [Extreme WebAssembly 1: pushing browsers to their limits](https://medium.com/leaningtech/extreme-webassembly-1-pushing-browsers-to-their-absolute-limits-56a393435323) — Leaning Technologies on stress-testing browser engines with WebAssembly. (summary from the issue)

## Packages and tools

- [jspm.dev](https://jspm.org/jspm-dev-release) — CDN that serves npm packages as ES modules for direct browser import. · area: frontend-ui

## Worth learning next

- How ESM CDNs convert CommonJS packages to ES modules, and the caching and integrity trade-offs.
- Following engine development through SpiderMonkey's or V8's public bug trackers.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/172e151b065eb18f)
