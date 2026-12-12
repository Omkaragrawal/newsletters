---
title: "ES.next News: OpenJS World talks; running JS on WebAssembly; promises & Node.js performance; implementing private fields; webpack…"
source: "ES.next News"
date: 2021-06-08
topic: nodejs
tags: [esnext-news, javascript, webassembly, promises, nodejs-performance, webpack]
link: ""
gmail_thread: "179ebc3637301a25"
---

## Summary

The issue collects the OpenJS World 2021 talk recordings and Lin Clark's Bytecode Alliance post on making JavaScript run fast inside WebAssembly. It also links James Snell's NearForm article on avoiding promise misuse in Node.js, how SpiderMonkey implemented private fields, a quick look at webpack module federation and an introduction to WebAssembly for JavaScript developers.

## Key takeaways

- OpenJS World 2021 talk descriptions and recordings are available from the OpenJS Foundation.
- The Bytecode Alliance runs a JavaScript engine compiled to WebAssembly and snapshots it after initialisation, so JS code can start quickly in Wasm-only environments such as edge platforms.
- Misused promises (for example creating far more than needed, or wrapping synchronous work in them) cost Node.js performance; James Snell explains how to avoid that.
- Webpack 5's module federation lets separately built and deployed apps share modules at runtime, a building block for micro-frontends.
- WebAssembly modules can be loaded and called from JavaScript, and the intro article explains the basics for JS developers.

## Links

- [OpenJS World 2021: descriptions and recordings of talks](https://openjsf.org/openjs-world-2021/) — The OpenJS Foundation's page with the talks from its 2021 conference. (summary from the issue)
- [Making JavaScript run fast on WebAssembly](https://bytecodealliance.org/articles/making-javascript-run-fast-on-webassembly) — Lin Clark on the Bytecode Alliance's approach to running JavaScript efficiently in WebAssembly. (summary from the issue)
- [Optimise Node.js performance by avoiding broken promises](https://www.nearform.com/blog/optimise-node-js-performance-avoiding-broken-promises/) — James Snell's NearForm article on promise mistakes that slow down Node.js apps. (summary from the issue)
- [Implementing private fields for JavaScript](https://www.mgaudet.ca/technical/2021/5/4/implementing-private-fields-for-javascript) — Matthew Gaudet on implementing private fields in SpiderMonkey. (summary from the issue)
- [A quick look at webpack module federation](https://h3manth.com/posts/webpack-module-federation/) — Hemanth's short introduction to webpack's module federation. (summary from the issue)
- [Introduction to WebAssembly for JavaScript developers](https://pascalpares.appspot.ovh/webassembly-for-javascript-developers/) — A primer on WebAssembly aimed at JavaScript developers. (summary from the issue)

## Packages and tools

- [webpack](https://www.npmjs.com/package/webpack) — Module bundler; version 5's module federation shares code between builds at runtime. · area: build-tooling
- [SpiderMonkey](https://spidermonkey.dev/) — Firefox's JavaScript engine, whose private fields implementation is described. · area: runtime

## Worth learning next

- Profiling promise-heavy Node code with `--cpu-prof` and clinic.js.
- JavaScript at the edge on Wasm-based runtimes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/179ebc3637301a25)
