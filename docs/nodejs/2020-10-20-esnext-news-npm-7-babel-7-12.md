---
title: "ES.next News: Npm v7.0.0; Babel 7.12.0; dead code elimination; JS library via Rust/Wasm; distributed data"
source: "ES.next News"
date: 2020-10-20
topic: nodejs
tags: [esnext-news, npm, babel, webassembly, crdt]
link: ""
gmail_thread: "17547022c4e24fb1"
---

## Summary

npm CLI 7.0.0 is out with workspaces, automatic installation of peer dependencies and a new lockfile format. The issue also covers Babel 7.12.0, an explainer on dead code elimination, lessons from writing a JavaScript library in Rust compiled to WebAssembly, and Automerge, a data structure for distributed editing.

## Key takeaways

- npm 7 adds workspaces, installs peer dependencies automatically, and uses a new package-lock.json format that can also read yarn.lock.
- Automatic peer-dependency installs can surface conflicts that npm 6 ignored, so check builds after upgrading.
- Babel 7.12.0 supports TypeScript 4.1, strings as import/export names and class static blocks.
- Dead code elimination removes code that can never run or whose results are unused; the article explains how JS tools do it.
- Automerge is a data structure that supports distributed editing with automatic merging of changes.

## Links

- [Presenting v7.0.0 of the npm CLI](https://github.blog/2020-10-13-presenting-v7-0-0-of-the-npm-cli/) — GitHub's announcement of npm 7 and its headline features: workspaces, peer-dependency installs and the new lockfile. (summary from the issue)
- [Babel 7.12.0: TypeScript 4.1, strings as import/export names, class static blocks](https://babeljs.io/blog/2020/10/15/7.12.0) — Babel's release post for 7.12.0 and the new syntax it supports. (summary from the issue)
- [Dead code elimination in JavaScript](https://debugpai.com/dead-code-elimination-in-javascript) — Explains how unused and unreachable code is removed from JavaScript bundles. (summary from the issue)
- [Results of authoring a JavaScript library with Rust and Wasm](https://nickb.dev/blog/results-of-authoring-a-js-library-with-rust-and-wasm) — An author reports what happened when writing a JavaScript library in Rust compiled to WebAssembly. (summary from the issue)
- [Automerge: data structure supporting distributed editing and automatic merging](https://github.com/automerge/automerge) — The repo for a JSON-like data structure that merges concurrent edits automatically. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager CLI; v7 adds workspaces, automatic peer-dependency installs and a new lockfile format. · area: build-tooling
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.12.0 adds TypeScript 4.1, string import/export names and class static blocks. · area: build-tooling
- [automerge](https://github.com/automerge/automerge) — Data structure for distributed editing with automatic merging. · area: utilities

## Worth learning next

- Try npm workspaces for a small monorepo and compare with Yarn workspaces.
- Learn the basics of CRDTs and how Automerge resolves concurrent edits.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17547022c4e24fb1)
