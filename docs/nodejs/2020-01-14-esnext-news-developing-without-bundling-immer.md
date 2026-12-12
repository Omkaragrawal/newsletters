---
title: "ES.next News: Developing without bundling; Immer 5.2.1; sizes of npm dependencies; overview of JS build tools; WebAssembly…"
source: "ES.next News"
date: 2020-01-14
topic: nodejs
tags: [esnext-news, javascript, es-modules, build-tooling, webassembly, deno]
link: ""
gmail_thread: "16fa470dd9c76fbb"
---

## Summary

The issue leads with Snowpack, which installs each npm dependency as a single-file ES module so web apps can be developed without a bundler. It also covers the Immer 5.2.1 release, a tool that shows the install size of each dependency, a newcomer's guide to what JS build tools do, and two talks on WebAssembly outside the browser and on Deno.

## Key takeaways

- Snowpack runs a one-time install that turns every package.json dependency into one ES module file under `web_modules/`, which you import directly during development with no build step.
- Before deploying, Snowpack can still tree-shake and minify, so you keep production optimisations without a dev-time bundler.
- Immer 5.2.1 fixes all known Map and Set issues (upgrade if you use them), shrinks the bundle to about 6 KB and partly rewrites the core for less memory use and better speed.
- why-npm-i-so-long lists how much each dependency in package.json weighs, a quick way to find what makes installs slow.
- WebAssembly beyond the browser and Deno were both conference-talk topics at the start of 2020, ahead of Deno 1.0.

## Links

- [Snowpack: developing web apps without bundling](https://www.snowpack.dev/) — Snowpack's site, describing a one-time install that converts each dependency into an ES module you can import without a bundler, with tree-shaking and minifying left for deployment. (summary from the issue)
- [Immer 5.2.1 releases](https://github.com/immerjs/immer/releases) — Immer's release page; 5.2.1 fixes Map and Set issues, cuts bundle size to about 6 KB and reduces memory use through a partial core rewrite. (summary from the issue)
- [why-npm-i-so-long](https://github.com/antonk52/why-npm-i-so-long) — A small tool that shows the size of each dependency listed in package.json. (summary from the issue)
- [The many jobs of JavaScript build tools](https://www.swyx.io/writing/jobs-of-js-build-tools/) — An article for newcomers that explains the different tasks build tools take on in a JS project. (summary from the issue)
- [WebAssembly beyond the browser](https://gotocph.com/2019/sessions/997/webassembly-beyond-the-browser) — A 45-minute GOTO Copenhagen talk on running WebAssembly outside web browsers. (summary from the issue)
- [Deno is a New Way to JavaScript](https://www.youtube.com/watch?v=1gIiZfSbEAE) — A 30-minute video introducing Deno, the JavaScript and TypeScript runtime from Node's original author. (summary from the issue)

## Packages and tools

- [snowpack](https://www.snowpack.dev/) — Installs npm dependencies as single-file ES modules so apps can be developed without bundling; optimises for production. · area: build-tooling
- [immer](https://github.com/immerjs/immer) — Immutable state through mutable-looking updates; 5.2.1 fixes Map/Set support, shrinks to about 6 KB and improves memory use. · area: utilities
- [why-npm-i-so-long](https://github.com/antonk52/why-npm-i-so-long) — Shows the size of each dependency in package.json. · area: build-tooling
- [Deno](https://github.com/denoland/deno) — JavaScript and TypeScript runtime presented in a conference talk. · area: runtime

## Worth learning next

- How native ES modules in the browser change the role of bundlers during development.
- WASI and running WebAssembly modules on the server.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16fa470dd9c76fbb)
