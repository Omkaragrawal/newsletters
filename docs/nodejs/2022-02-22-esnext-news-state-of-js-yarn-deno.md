---
title: "ES.next News: “State of JS 2021” survey; Yarn 3.2; Deno 1.19; wrapper objects; JS—Node.js vs. browsers"
source: "ES.next News"
date: 2022-02-22
topic: nodejs
tags: [esnext-news, state-of-js, yarn, deno, javascript]
link: ""
gmail_thread: "17f21e4ec9f93085"
---

## Summary

The results of the State of JS 2021 survey lead this issue, followed by Yarn 3.2 with its new `yarn explain` command and Deno 1.19 with dependency vendoring and permission prompts on by default. Two explainers round it out: how wrapper objects work for primitive values, and how JavaScript in Node.js differs from JavaScript in the browser.

## Key takeaways

- The State of JS 2021 results are out, showing which language features, libraries and tools developers use and like.
- Yarn 3.2 adds `yarn explain` to describe error codes, libc-aware package selection, and previews the next major version.
- Deno 1.19 adds `deno vendor` to store remote dependencies locally in the project.
- In Deno 1.19 the interactive permission prompt is the default, and files, sockets and stdio are exposed as web streams.
- Primitives like strings and numbers get methods through temporary wrapper objects (`String`, `Number`, ...), which is why `'abc'.length` works.
- Node.js and browsers share the language but differ in globals, module systems and APIs (file system and process access versus DOM and window).

## Links

- [State of JS 2021 results](https://2021.stateofjs.com/en-US/) — The yearly developer survey's results on JavaScript features, frameworks, tools and usage. (summary from the issue)
- [Yarn 3.2: libc, yarn explain, next major](https://dev.to/arcanis/yarn-32-libc-yarn-explain-next-major--o22) — Yarn's maintainer announces version 3.2 with `yarn explain`, libc-specific package handling and plans for the next major. (summary from the issue)
- [Deno 1.19](https://deno.com/blog/v1.19) — Release post for Deno 1.19: vendoring of dependencies, permission prompts by default and web streams for files, sockets and stdio. (summary from the issue)
- [What are wrapper objects for primitive values?](https://2ality.com/2022/02/wrapper-objects.html) — A 2ality post explaining the wrapper classes behind primitive values and how they relate to the primitives. (summary from the issue)
- [Comparing Node.js JavaScript to JavaScript in the browser](https://css-tricks.com/node-javascript-compared-to-javascript/) — A CSS-Tricks article comparing the JavaScript environment in Node.js with the one in browsers. (summary from the issue)

## Packages and tools

- [yarn](https://www.npmjs.com/package/yarn) — Package manager; 3.2 adds `yarn explain` and libc-aware installs. · area: build-tooling
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.19 adds `deno vendor`, default permission prompts and web-stream I/O. · area: runtime

## Worth learning next

- Read the State of JS results to see which backend and testing tools are gaining ground.
- Compare Node's globals and module system with browser and Deno environments when writing universal code.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f21e4ec9f93085)
