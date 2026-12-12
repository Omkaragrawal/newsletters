---
title: "ES.next News: Rome Tools, Inc.; esbuild-based tool; import maps; base 10 values; implementing private fields; Node.js shell…"
source: "ES.next News"
date: 2021-05-11
topic: nodejs
tags: [esnext-news, javascript, build-tools, shell-scripting, import-maps, spidermonkey]
link: ""
gmail_thread: "1795b9167f65f436"
---

## Summary

Rome becomes a company (Rome Tools, Inc.) to build its all-in-one JavaScript toolchain. The issue also lists Hammer (an esbuild-based build tool), the JSPM import map generator, a talk on decimal values, how SpiderMonkey implemented private fields, Google's zx for shell scripts in Node, SpiderMonkey's new website and James Snell's talk on using promises correctly.

## Key takeaways

- Rome Tools, Inc. was founded to fund full-time work on Rome, a single tool meant to replace linters, formatters, compilers and bundlers.
- zx from Google lets you write shell scripts in JavaScript: `$` runs commands with template literals and returns promises, with helpers for files and prompts.
- Hammer is a build tool for browser and Node.js apps built on esbuild.
- JSPM Generator creates import maps for packages, so browsers can load npm dependencies as native modules.
- A Decimal proposal for exact base-10 numbers would avoid floating-point surprises like `0.1 + 0.2 !== 0.3`, which matters for money.
- James Snell's talk walks through common mistakes people make with promises and how to use them correctly.

## Links

- [Announcing Rome Tools, Inc.](https://rome.tools/blog/announcing-rome-tools-inc/) — Rome's announcement that it is now backed by a company. (summary from the issue)
- [Hammer: build tool for browser and Node.js applications](https://github.com/sinclairzx81/hammer) — Repo for an esbuild-based build tool. (summary from the issue)
- [JSPM Generator: package import map generation tool](https://github.com/jspm/generator) — Repo for JSPM's import map generator. (summary from the issue)
- [Decimal (base 10) values for JavaScript](https://www.youtube.com/watch?v=XuWhe6jgq5E) — A 38-minute talk on the proposal to add decimal numbers to JavaScript. (summary from the issue)
- [Implementing private fields for JavaScript](https://www.mgaudet.ca/technical/2021/5/4/implementing-private-fields-for-javascript) — Matthew Gaudet on how private fields were implemented in SpiderMonkey. (summary from the issue)
- [zx: tool and library for Node.js-based shell scripts](https://github.com/google/zx) — Repo for Google's zx, which makes Node.js usable for shell scripting. (summary from the issue)
- [SpiderMonkey now has a logo and a website](https://spidermonkey.dev/) — The new home page for Firefox's JavaScript and WebAssembly engine. (summary from the issue)
- [Broken Promises: how to use Promises correctly](https://www.youtube.com/watch?v=XV-u_Ow47s0) — A 34-minute talk by James Snell on promise pitfalls. (summary from the issue)

## Packages and tools

- [Rome](https://rome.tools/) — All-in-one JavaScript toolchain, now developed by Rome Tools, Inc. · area: build-tooling
- [Hammer](https://github.com/sinclairzx81/hammer) — esbuild-based build tool for browser and Node.js apps. · area: build-tooling
- [@jspm/generator](https://github.com/jspm/generator) — Generates import maps for packages. · area: build-tooling
- [zx](https://github.com/google/zx) — Write shell scripts in JavaScript on Node.js. · area: cli-terminal
- [SpiderMonkey](https://spidermonkey.dev/) — Firefox's JavaScript and WebAssembly engine, now with its own website. · area: runtime
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast bundler that Hammer builds on. · area: build-tooling

## Worth learning next

- Replacing bash deploy scripts with zx in a Node project.
- Handling money in JavaScript today (integer cents, decimal.js) until a Decimal type exists.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1795b9167f65f436)
