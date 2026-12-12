---
title: "ES.next News: Node.js 13.2.0; ESLint v6.7.0; Pika package registry; fixing module specifiers; standalone WebAssembly binaries"
source: "ES.next News"
date: 2019-11-26
topic: nodejs
tags: [esnext-news, nodejs-releases, es-modules, eslint, webassembly]
link: ""
gmail_thread: "16ea820bb9974a2c"
---

## Summary

The headline is Node.js 13.2.0 shipping ES modules support without a flag, which makes cross-platform code and npm publishing simpler. The issue also covers ESLint 6.7.0, the Pika package registry, a codemod that makes import specifiers explicit, and building standalone WebAssembly binaries with Emscripten.

## Key takeaways

- Node.js 13.2.0 removes the `--experimental-modules` flag, so native ES modules work out of the box (still marked experimental).
- Native ESM in Node and browsers needs explicit file names in import specifiers; `fix-es-imports` rewrites Node-style shorthand imports to full paths.
- Packages that serve both ESM and CommonJS consumers need a deliberate layout; the issue points to a guide on hybrid npm packages.
- ESLint 6.7.0 adds an API for rules to suggest fixes, `ignorePatterns` in config files and five new rules.
- The Pika registry formats, configures, builds and publishes packages on the registry side, leaving less to set up locally.
- Emscripten can now emit standalone WebAssembly binaries that run outside the web, for example in Wasm runtimes.

## Links

- [Node.js 13.2.0: built-in unflagged support for ECMAScript modules](https://medium.com/@nodejs/announcing-core-node-js-support-for-ecmascript-modules-c5d6dc29b663) — The Node.js project announces ES modules support enabled by default in 13.2.0. (summary from the issue)
- [Hybrid npm packages (ESM and CommonJS)](https://2ality.com/2019/10/hybrid-npm-packages.html) — A guide to structuring npm packages so both ES module and CommonJS users can consume them. (summary from the issue)
- [ESLint v6.7.0 released](https://eslint.org/blog/2019/11/eslint-v6.7.0-released) — ESLint release with a suggestions API for fixes, `ignorePatterns` and five new rules. (summary from the issue)
- [Pika package registry](https://www.pika.dev/registry/) — Page for a package registry that handles formatting, configuring, building and publishing for you. (summary from the issue)
- [fix-es-imports](https://github.com/billinghamj/fix-es-imports) — Repository for a tool that upgrades import statements to explicit file names as native ESM requires. (summary from the issue)
- [Outside the web: standalone WebAssembly binaries via Emscripten](https://v8.dev/blog/emscripten-standalone-wasm) — V8 blog post on using Emscripten to produce Wasm binaries that run without a JavaScript host page. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 13.2.0 enables ES modules without a flag. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 6.7.0 adds a suggestions API, ignorePatterns and five rules. · area: build-tooling
- [Pika registry](https://www.pika.dev/registry/) — Package registry that builds and publishes packages server-side. · area: build-tooling
- [fix-es-imports](https://github.com/billinghamj/fix-es-imports) — Codemod that rewrites import specifiers to explicit file names for native ESM. · area: build-tooling
- [Emscripten](https://emscripten.org/) — C/C++ to WebAssembly compiler; can now output standalone Wasm binaries. · area: build-tooling

## Worth learning next

- Migrate a small Node.js service to native ESM and note what changes (file extensions, `__dirname`, JSON imports).
- Learn the package.json `exports` and `type` fields for publishing dual ESM/CommonJS packages.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16ea820bb9974a2c)
