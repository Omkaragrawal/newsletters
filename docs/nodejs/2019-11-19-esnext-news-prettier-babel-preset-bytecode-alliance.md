---
title: "ES.next News: Prettier 1.19; new Babel preset; Bytecode Alliance (WebAssembly); 2 new npm features; network information API; modern WebAssembly"
source: "ES.next News"
date: 2019-11-19
topic: nodejs
tags: [esnext-news, javascript, webassembly, babel, npm]
link: ""
gmail_thread: "16e840d0c48105a6"
---

## Summary

The issue opens with Prettier 1.19 and a new Babel preset aimed at browsers that support ES modules. It also covers the launch of the Bytecode Alliance for WebAssembly outside the browser, two features in npm 6.13.0, the Network Information API and a talk on modern WebAssembly.

## Key takeaways

- Prettier 1.19 adds configurable indentation inside Vue script and style blocks, TypeScript 3.7 support (optional chaining and friends) and the partial application proposal syntax.
- `@babel/preset-modules` targets the same browsers as `@babel/preset-env` with `targets.esmodules: true` (Edge 16+, Safari 10.1+, Firefox 60+, Chrome 61+), but works around specific browser bugs instead of compiling down to older syntax, so output is smaller.
- The Bytecode Alliance was founded by Mozilla, Fastly, Intel and Red Hat to build a secure-by-default, composable WebAssembly runtime stack beyond the browser.
- npm 6.13.0 reads the new `funding` field in package.json and has a refreshed HTML view for `npm help <command> --viewer browser`.
- The Network Information API exposes the connection type (cellular, Bluetooth and so on) and effective speed (slow-2g to 4g), useful for adaptive loading.

## Links

- [Prettier 1.19: Long awaited Vue option, TypeScript 3.7 and new JavaScript features](https://prettier.io/blog/2019/11/09/1.19.0.html) — Prettier release post with the Vue indentation option, TypeScript 3.7 support and new syntax support. (summary from the issue)
- [@babel/preset-modules](https://github.com/babel/preset-modules) — Repository for a Babel preset that targets module-supporting browsers and patches around their bugs instead of downgrading syntax. (summary from the issue)
- [Announcing the Bytecode Alliance](https://hacks.mozilla.org/2019/11/announcing-the-bytecode-alliance/) — Mozilla announces an industry group with Fastly, Intel and Red Hat to build a secure, composable future for WebAssembly. (summary from the issue)
- [Two new features in npm 6.13.0](https://dev.to/ruyadorno/npm-6-13-0-7f3) — An npm team member describes funding info in package.json and the new look of `npm help` output in the browser. (summary from the issue)
- [Exploring the Network Information API](https://www.sitepen.com/blog/exploring-the-network-information-api/) — SitePen post on the browser API that reports connection type and speed. (summary from the issue)
- [Oh the things you'll compile – modern WebAssembly](https://www.youtube.com/watch?v=kZrl91SPSpc) — A 25-minute talk on what can be compiled to WebAssembly today and the current tooling. (summary from the issue)

## Packages and tools

- [prettier](https://www.npmjs.com/package/prettier) — Opinionated code formatter; 1.19 adds a Vue indentation option and TypeScript 3.7 support. · area: build-tooling
- [@babel/preset-modules](https://github.com/babel/preset-modules) — Babel preset for ES-module-capable browsers that fixes their bugs instead of transpiling down. · area: build-tooling
- [@babel/preset-env](https://www.npmjs.com/package/@babel/preset-env) — Babel's target-based preset, the baseline the new preset is compared against. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager; 6.13.0 supports the `funding` field and a new `npm help` browser view. · area: build-tooling

## Worth learning next

- Compare transpile targets for Node.js libraries and ship modern syntax where consumers allow it.
- Follow WebAssembly runtimes outside the browser (WASI) as a sandboxing option for server-side plugins.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16e840d0c48105a6)
