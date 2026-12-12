---
title: "ES.next News: JS minification benchmarks; multi-processing library Parallel.js; ES2021 edition of “Impatient JS”; ESM in Node.js; npm 7; V8 v8.9"
source: "ES.next News"
date: 2021-02-09
topic: nodejs
tags: [esnext-news, javascript, minification, esm, npm, v8]
link: ""
gmail_thread: "17787735d36f0654"
---

## Summary

The issue leads with a benchmark repo comparing six JavaScript minifiers, plus Parallel.js for multi-core processing. It also points to the ES2021 edition of "JavaScript for impatient programmers", a practical guide to ES modules in Node.js, an overview of npm 7 and the V8 8.9 release with top-level await.

## Key takeaways

- A public benchmark compares babel-minify, esbuild, google-closure-compiler, swc, terser and uglify-js on output size and speed, which helps choose a minifier for a build pipeline.
- Parallel.js offers a simple API for spreading work over several cores (Web Workers in the browser, child processes in Node).
- npm 7 became the default npm and brought workspaces, automatic installation of peer dependencies and a new lockfile format.
- V8 8.9 enables top-level `await` in modules by default and speeds up calls where the argument count doesn't match the parameter count.
- Gil Tayar's guide walks through using native ES modules in Node.js step by step.

## Links

- [JS minification benchmarks](https://github.com/privatenumber/minification-benchmarks) — A GitHub repo benchmarking babel-minify, esbuild, google-closure-compiler, swc, terser and uglify-js. (summary from the issue)
- [Parallel.js: easy multi-core processing with JavaScript](https://parallel.js.org/) — Homepage of a library for running JavaScript work across several cores. (summary from the issue)
- [ES2021 edition of "JavaScript for impatient programmers"](https://exploringjs.com/impatient-js/) — Axel Rauschmayer's book, updated for ES2021 and free to read online. (summary from the issue)
- [Using JS Modules (ESM) in Node.js: A Practical Guide (Part 1)](https://gils-blog.tayar.org/posts/using-jsm-esm-in-nodejs-a-practical-guide-part-1/) — Gil Tayar's first part of a hands-on guide to ES modules in Node.js. (summary from the issue)
- [npm 7 is now the standard, here is what you'll get](https://justfrontendthings.com/post/npm-7-now-standard) — An overview of what changes for developers now that npm 7 is the default. (summary from the issue)
- [V8 release v8.9: top-level await and more](https://v8.dev/blog/v8-release-89) — V8 release notes for 8.9, headlined by top-level await. (summary from the issue)

## Packages and tools

- [minification-benchmarks](https://github.com/privatenumber/minification-benchmarks) — Benchmark suite comparing JavaScript minifiers. · area: build-tooling
- [babel-minify](https://www.npmjs.com/package/babel-minify) — Babel-based JavaScript minifier, one of the benchmarked tools. · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast Go-based bundler and minifier, one of the benchmarked tools. · area: build-tooling
- [google-closure-compiler](https://www.npmjs.com/package/google-closure-compiler) — Google's optimizing JavaScript compiler, one of the benchmarked tools. · area: build-tooling
- [swc](https://github.com/swc-project/swc) — Rust-based JavaScript/TypeScript compiler and minifier, one of the benchmarked tools. · area: build-tooling
- [terser](https://www.npmjs.com/package/terser) — Widely used ES2015+ minifier, one of the benchmarked tools. · area: build-tooling
- [uglify-js](https://www.npmjs.com/package/uglify-js) — Classic JavaScript minifier, one of the benchmarked tools. · area: build-tooling
- [Parallel.js](https://parallel.js.org/) — Library for multi-core processing in JavaScript. · area: utilities
- [npm](https://www.npmjs.com/package/npm) — Package manager; npm 7 is now the default version. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript engine; 8.9 ships top-level await and faster mismatched-argument calls. · area: runtime

## Worth learning next

- Worker threads in Node.js as the built-in way to use more than one core.
- npm workspaces for monorepos.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17787735d36f0654)
